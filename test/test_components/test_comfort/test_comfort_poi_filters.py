from unittest.mock import patch

import geopandas as gpd
import numpy as np
import pytest
import responses
import shapely
from geopandas.testing import assert_geodataframe_equal
from ohsome_filter_to_sql import validate_filter
from pytest_approval import verify
from responses.registries import OrderedRegistry
from shapely import Point

from walkability.components.comfort.comfort_poi_filters import (
    PointsOfInterest,
    apply_isochrones_to_paths,
    distance_enrich_paths,
    get_ohsome_filter,
    real_isochrones,
)
from walkability.components.utils.geometry import CAN_DEFAULT_CRS


@pytest.mark.vcr
def test_distance_enrich_paths(default_aoi_paths, default_aoi, parametrized_ohsome_client, default_ors_settings):
    """Test distance_enrich_paths with several POIs and with proper isochrones."""
    bins = [100, 200, 300, 400, 500]
    received = distance_enrich_paths(
        paths=default_aoi_paths,
        aoi=default_aoi,
        poi_type=PointsOfInterest.DRINKING_WATER,
        ohsome_client=parametrized_ohsome_client,
        ors_settings=default_ors_settings,
        bins=bins,
    )

    valid_values = bins + [0, np.nan]
    assert all(received['value'].isin(valid_values))


def test_distance_enrich_paths_one_poi(default_aoi_paths, default_aoi, default_ohsome_client_v2, default_ors_settings):
    """Test distance_enrich_paths with just one POI returned, and approximate isochrones (i.e. with buffer)."""
    # Ohsome response is mocked, so don't parametrize

    single_poi = gpd.GeoDataFrame(data={'value': [0]}, geometry=[Point(8.70026, 49.40951)], crs=CAN_DEFAULT_CRS)

    with patch('walkability.components.comfort.comfort_poi_filters.request_pois', return_value=single_poi):
        default_ors_settings.ors_isochrone_max_request_number = 0  # approximate isochrones with a buffer
        received = distance_enrich_paths(
            paths=default_aoi_paths,
            aoi=default_aoi,
            poi_type=PointsOfInterest.DRINKING_WATER,
            ohsome_client=default_ohsome_client_v2,
            ors_settings=default_ors_settings,
            bins=[50],
        )

    valid_values = [0, 50, np.nan]
    assert all(received['value'].isin(valid_values))


COMPUTED_POIS = {PointsOfInterest.DRINKING_WATER, PointsOfInterest.SEATING, PointsOfInterest.PUBLIC_TOILET}


@pytest.mark.parametrize('poi', argvalues=COMPUTED_POIS)
def test_get_ohsome_filter(poi):
    received = get_ohsome_filter(poi=poi)
    validate_filter(received)


@pytest.mark.parametrize('poi', argvalues=set(PointsOfInterest) - COMPUTED_POIS)
def test_get_ohsome_filter_no_filter(poi):
    with pytest.raises(NotImplementedError):
        get_ohsome_filter(poi=poi)


def test_distance_enrich_paths_empty_response(
    default_aoi_paths, default_aoi, default_ors_settings, default_ohsome_client_v2
):
    # It doesn't matter which ohsome client we have, because we mock an empty response
    with patch('walkability.components.comfort.comfort_poi_filters.request_pois', return_value=gpd.GeoDataFrame()):
        received = distance_enrich_paths(
            default_aoi_paths,
            default_aoi,
            poi_type=PointsOfInterest.DRINKING_WATER,
            ohsome_client=default_ohsome_client_v2,
            ors_settings=default_ors_settings,
            bins=[100, 200, 300, 400, 500],
        )
    assert all(received['value'].isna())


def test_apply_isochrones_to_paths():
    paths = gpd.GeoDataFrame(geometry=[shapely.LineString([(0, 0), (0, 3)])])

    isos = gpd.GeoDataFrame(
        data={'value': [100.0, 200.0]},
        geometry=[shapely.Point(0.0, 0.0).buffer(1), shapely.Point(0.0, 0.0).buffer(2)],
    )

    expected_result = gpd.GeoDataFrame(
        data={'value': [100.0, 200.0, None]},
        geometry=[
            shapely.LineString([(0, 0), (0, 1)]),
            shapely.LineString([(0, 1), (0, 2)]),
            shapely.LineString([(0, 2), (0, 3)]),
        ],
    )
    received = apply_isochrones_to_paths(isos, paths=paths)

    assert_geodataframe_equal(received, expected_result)


def test_real_isochrones_one_bin_failure(default_ors_settings):
    ors_settings_low_batch = default_ors_settings.model_copy()
    ors_settings_low_batch.ors_isochrone_max_batch_size = 1

    pois = gpd.GeoSeries.from_xy(x=list(range(3)), y=list(range(3)), crs=CAN_DEFAULT_CRS)

    with open('test/test_resources/test_real_isochrones.json') as file:
        working_isochrones = file.read()

    with responses.RequestsMock(registry=OrderedRegistry) as mock:
        mock.post(
            'https://api.heigit.org/openrouteservice/v2/isochrones/foot-walking/geojson',
            json={
                'error': {'code': 3099, 'message': 'Unable to build an isochrone map.'},
            },
            status=500,
        )

        mock.post(
            'https://api.heigit.org/openrouteservice/v2/isochrones/foot-walking/geojson',
            body=working_isochrones,
        )
        mock.post('https://api.heigit.org/openrouteservice/v2/isochrones/foot-walking/geojson', body=working_isochrones)

        received = real_isochrones(pois=pois, bins=[0, 1, 2], ors_settings=ors_settings_low_batch)

        verify(received.to_json(indent=2))

from enum import Enum

from pydantic import BaseModel, Field

from walkability.core.settings import FeatureFlags


class WalkabilityIndicators(Enum):
    NONE = 'None'
    SLOPE = 'Slope'
    NATURALNESS = 'Greenness'
    DETOURS = 'Detour Factor'


feature_flags = FeatureFlags()


class ComputeInputWalkability(BaseModel):
    optional_indicator: WalkabilityIndicators = Field(
        title='Optional indicators',
        description='Computing these indicators for large areas may exceed '
        'the time limit for individual assessments in the Climate Action Navigator.',
        examples=[WalkabilityIndicators.NONE],
        default=WalkabilityIndicators.NONE,
    )

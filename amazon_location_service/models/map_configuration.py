from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MapConfiguration(SdkBaseModel):
    style: str = Field(alias="Style")
    """Specifies the map style selected from an available data provider. Valid Esri map styles: VectorEsriDarkGrayCanvas
    – The Esri Dark Gray Canvas map style. A vector basemap with a dark gray, neutral background with minimal colors,
    labels, and features that's designed to draw attention to your thematic content. RasterEsriImagery – The Esri
    Imagery map style. A raster basemap that provides one meter or better satellite and aerial imagery in many parts of
    the world and lower resolution satellite imagery worldwide. VectorEsriLightGrayCanvas – The Esri Light Gray Canvas
    map style, which provides a det"""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """Specifies the political view for the style. Leave unset to not use a political view, or, for styles that support
    specific political views, you can choose a view, such as IND for the Indian view. Default is unset. Not all map
    resources or styles support political view styles. See Political views for more information."""

    custom_layers: Optional[list[str]] = Field(default=UNSET, alias="CustomLayers")
    """Specifies the custom layers for the style. Leave unset to not enable any custom layer, or, for styles that
    support custom layers, you can enable layer(s), such as POI layer for the VectorEsriNavigation style. Default is
    unset. Not all map resources or styles support custom layers. See Custom Layers for more information."""


class MapConfigurationDict(TypedDict):
    style: str
    political_view: NotRequired[str]
    custom_layers: NotRequired[list[str]]

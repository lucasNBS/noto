from drf_spectacular.utils import extend_schema_view

from core.docs import resource_actions

from .serializers import FoldersSerializer

folders = extend_schema_view(
    **resource_actions(
        "folder", FoldersSerializer, "List accessible folders", "Delete a folder as its creator"
    )
)

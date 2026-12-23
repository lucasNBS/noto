from drf_spectacular.utils import extend_schema_view

from core.docs import resource_actions

from .serializers import TagSerializer

tag = extend_schema_view(
    **resource_actions("tag", TagSerializer, "List your tags", "Delete your tag")
)

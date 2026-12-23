from drf_spectacular.utils import extend_schema_view
from rest_framework import serializers

from core.docs import operation


class GrantSerializer(serializers.Serializer):
    user = serializers.IntegerField(help_text="User ID.")
    type = serializers.ChoiceField(choices=["READER", "EDITOR"])


class PermissionResultSerializer(serializers.Serializer):
    data = serializers.IntegerField(help_text="Note or folder ID.")
    user = serializers.IntegerField()
    id = serializers.IntegerField()
    type = serializers.ChoiceField(choices=["READER", "EDITOR", "CREATOR"])


def collection(resource):
    return extend_schema_view(
        get=operation(
            f"List permissions for a {resource} you created",
            responses={200: PermissionResultSerializer(many=True)},
            errors=(404,),
        ),
        post=operation(
            f"Grant access to a {resource} you created",
            description=f"Use the {resource} ID in the path. Each user can have one grant.",
            request=GrantSerializer,
            responses={201: PermissionResultSerializer},
            errors=(400, 404),
        ),
    )


def detail(resource):
    return extend_schema_view(
        get=operation(
            f"Get a {resource} permission by permission ID",
            responses={200: PermissionResultSerializer},
            errors=(404,),
        ),
        patch=operation(
            f"Change a {resource} permission by permission ID",
            description="Supply all three fields. Creator permissions cannot be changed.",
            request={
                "application/json": {
                    "type": "object",
                    "required": ["user", "data", "type"],
                    "properties": {
                        "user": {"type": "integer"},
                        "data": {"type": "integer", "description": f"The {resource} ID."},
                        "type": {"type": "string", "enum": ["READER", "EDITOR"]},
                    },
                }
            },
            responses={200: PermissionResultSerializer},
            errors=(400, 404),
        ),
        delete=operation(
            f"Revoke a {resource} permission by permission ID",
            description="Creator permissions cannot be revoked.",
            responses={204: None},
            errors=(400, 404),
        ),
    )


note_permissions = collection("note")
folder_permissions = collection("folder")
detail_note_permission = detail("note")
detail_folder_permission = detail("folder")
list_user_permissions = extend_schema_view(
    get=operation("List your permissions", responses={200: PermissionResultSerializer(many=True)})
)

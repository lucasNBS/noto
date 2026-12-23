from drf_spectacular.utils import OpenApiParameter, extend_schema_view
from rest_framework import serializers

from core.docs import operation, resource_actions

from .serializers import NoteSerializer


class CreateNoteSerializer(NoteSerializer):
    tags = serializers.ListField(child=serializers.IntegerField(), help_text="Use [] for no tags.")


def note_list(summary, *parameters, description=None):
    return operation(
        summary,
        description=description,
        parameters=[
            *parameters,
            OpenApiParameter("title", description="Case-insensitive title substring."),
            OpenApiParameter(
                "start-date", description="Created at or after this ISO 8601 date/time."
            ),
            OpenApiParameter(
                "end-date", description="Created at or before this ISO 8601 date/time."
            ),
            OpenApiParameter("tags", description="Each digit is treated as a separate tag ID."),
        ],
        responses={200: NoteSerializer(many=True)},
    )


actions = resource_actions(
    "note", NoteSerializer, "List notes", "Move a note to trash as its creator"
)
actions.update(
    list=note_list("List accessible notes, including trash"),
    create=operation(
        "Create a note",
        request=CreateNoteSerializer,
        responses={201: NoteSerializer},
        errors=(400,),
    ),
    folder=note_list(
        "List accessible notes in a folder",
        OpenApiParameter("folder_id", int, OpenApiParameter.PATH, description="Folder ID."),
        description="Requires access to the folder and each returned note. Excludes trash.",
    ),
    shared=note_list("List notes shared with you, including trash"),
    starred=note_list("List your starred notes outside the trash"),
    trash=note_list("List accessible notes in the trash"),
    favorite=operation("Toggle a star on a note", request=None, responses={200: NoteSerializer}),
    restore_note=operation(
        "Restore a deleted note with creator permission",
        request=None,
        responses={200: NoteSerializer},
    ),
)
notes = extend_schema_view(**actions)

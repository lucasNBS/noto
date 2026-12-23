from drf_spectacular.utils import OpenApiResponse, extend_schema


def operation(summary, *, responses, errors=(), **kwargs):
    messages = {
        400: "Invalid request data.",
        403: "Authentication failed or access denied.",
        404: "Resource not found.",
    }
    return extend_schema(
        summary=summary,
        auth=[{"access_token": []}, {"sessionid": []}],
        responses={
            **responses,
            **{code: OpenApiResponse(description=messages[code]) for code in (403, *errors)},
        },
        **kwargs,
    )


def resource_actions(name, serializer, list_summary, delete_summary):
    return dict(
        list=operation(list_summary, responses={200: serializer(many=True)}),
        create=operation(f"Create a {name}", responses={201: serializer}, errors=(400,)),
        retrieve=operation(f"Get a {name}", responses={200: serializer}, errors=(404,)),
        update=operation(f"Replace a {name}", responses={200: serializer}, errors=(400, 404)),
        partial_update=operation(
            f"Update selected {name} fields", responses={200: serializer}, errors=(400, 404)
        ),
        destroy=operation(delete_summary, responses={204: None}, errors=(404,)),
    )

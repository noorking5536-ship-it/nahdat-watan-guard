from workers import WorkerEntrypoint, Response
from urllib.parse import urlparse

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        path = urlparse(request.url).path

        if path == "/TIKTOK_FILE_NAME.txt":
            return Response(
                "TIKTOK_VERIFICATION_CONTENT",
                headers={"Content-Type": "text/plain"}
            )

        return Response(
            "NAHDAT WATAN GUARD V3.0\n"
            "Account: @irak10i\n"
            "Python Worker: Online\n"
            "TikTok connection: Pending"
        )

    async def scheduled(self, controller, env, ctx):
        print("Scheduled test: @irak10i")

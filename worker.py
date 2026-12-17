from workers import WorkerEntrypoint, Response

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return Response(
            "NAHDAT WATAN GUARD V3.0\n"
            "Account: @irak10i\n"
            "Python Worker: Online\n"
            "TikTok connection: Pending"
        )

    async def scheduled(self, controller, env, ctx):
        print("Scheduled test: @irak10i")

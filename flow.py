from datetime import timedelta
from temporalio import activity, workflow
from temporalio.common import RetryPolicy
from temporalio.exceptions import ApplicationError


@activity.defn
async def ship() -> int:
    number = activity.info().attempt
    if number < 3:
        raise ApplicationError("simulated carrier timeout")
    return number


@workflow.defn
class Delivery:
    @workflow.run
    async def run(self) -> int:
        return await workflow.execute_activity(
            ship, start_to_close_timeout=timedelta(seconds=4),
            schedule_to_close_timeout=timedelta(seconds=25),
            retry_policy=RetryPolicy(initial_interval=timedelta(seconds=1),
                                     maximum_attempts=3))

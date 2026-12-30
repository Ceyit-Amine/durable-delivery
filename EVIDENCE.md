# Lab 14 execution

UTC 2026-12-30T16:32:08.574604+00:00

## Build

~~~text
$ docker build --progress=plain -t ep25-check-14:local .
Build finished. See image ID below.
Exit 0
~~~

## Image

~~~text
$ docker image inspect ep25-check-14:local --format {{.Id}}
sha256:a6b3e8e61ddaaf9cbb71b215313dc940b7e600174b44de37db218c0e3a6b7e44
Exit 0
~~~

## Demo

~~~text
$ docker run --rm --network none --memory 1g --cpus 2 ep25-check-14:local
temporal version 1.4.1 (Server 1.28.0, UI 2.39.0)
Completing activity as failed ({'activity_id': '1', 'activity_type': 'ship', 'attempt': 1, 'namespace': 'default', 'task_queue': 'delivery-609076ccc38a49cabb3396aa7d25ca3e', 'workflow_id': 'delivery-609076ccc38a49cabb3396aa7d25ca3e', 'workflow_run_id': '01a2c7cb-8095-7bf7-bcd1-67bcfeba4818', 'workflow_type': 'Delivery'})
Traceback (most recent call last):
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 409, in _handle_start_activity_task
    result = await self._execute_activity(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 770, in _execute_activity
    return await impl.execute_activity(input)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 979, in execute_activity
    return await input.fn(*input.args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lab/flow.py", line 11, in ship
    raise ApplicationError("simulated carrier timeout")
temporalio.exceptions.ApplicationError: simulated carrier timeout
Completing activity as failed ({'activity_id': '1', 'activity_type': 'ship', 'attempt': 2, 'namespace': 'default', 'task_queue': 'delivery-609076ccc38a49cabb3396aa7d25ca3e', 'workflow_id': 'delivery-609076ccc38a49cabb3396aa7d25ca3e', 'workflow_run_id': '01a2c7cb-8095-7bf7-bcd1-67bcfeba4818', 'workflow_type': 'Delivery'})
Traceback (most recent call last):
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 409, in _handle_start_activity_task
    result = await self._execute_activity(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 770, in _execute_activity
    return await impl.execute_activity(input)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 979, in execute_activity
    return await input.fn(*input.args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lab/flow.py", line 11, in ship
    raise ApplicationError("simulated carrier timeout")
temporalio.exceptions.ApplicationError: simulated carrier timeout
attempts, replayed result (3, 3)
Exit 0
~~~

## Acceptance

~~~text
$ docker run --rm --network none --memory 1g --cpus 2 ep25-check-14:local python -m unittest -v
temporal version 1.4.1 (Server 1.28.0, UI 2.39.0)
test_recovery (test_demo.Acceptance.test_recovery) ... Completing activity as failed ({'activity_id': '1', 'activity_type': 'ship', 'attempt': 1, 'namespace': 'default', 'task_queue': 'delivery-c872c76b9a21482293ed57f45f022539', 'workflow_id': 'delivery-c872c76b9a21482293ed57f45f022539', 'workflow_run_id': '01a2c7cb-96d8-722d-b425-4989ba339584', 'workflow_type': 'Delivery'})
Traceback (most recent call last):
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 409, in _handle_start_activity_task
    result = await self._execute_activity(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 770, in _execute_activity
    return await impl.execute_activity(input)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 979, in execute_activity
    return await input.fn(*input.args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lab/flow.py", line 11, in ship
    raise ApplicationError("simulated carrier timeout")
temporalio.exceptions.ApplicationError: simulated carrier timeout
Completing activity as failed ({'activity_id': '1', 'activity_type': 'ship', 'attempt': 2, 'namespace': 'default', 'task_queue': 'delivery-c872c76b9a21482293ed57f45f022539', 'workflow_id': 'delivery-c872c76b9a21482293ed57f45f022539', 'workflow_run_id': '01a2c7cb-96d8-722d-b425-4989ba339584', 'workflow_type': 'Delivery'})
Traceback (most recent call last):
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 409, in _handle_start_activity_task
    result = await self._execute_activity(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 770, in _execute_activity
    return await impl.execute_activity(input)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/temporalio/worker/_activity.py", line 979, in execute_activity
    return await input.fn(*input.args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lab/flow.py", line 11, in ship
    raise ApplicationError("simulated carrier timeout")
temporalio.exceptions.ApplicationError: simulated carrier timeout
ok

----------------------------------------------------------------------
Ran 1 test in 3.406s

OK
Exit 0
~~~

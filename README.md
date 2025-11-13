## Test airflow

* create a virtual environment

* install Airflow:

  ```pip install "apache-airflow[celery]==3.1.2" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.1.2/constraints-3.10.txt"```

* modify nginx.conf to forward the requests to the port 8080

* run `docker-compose up`

* generate / overwrite the Airflow config file:

  `airflow config list --defaults > ~/airflow/airflow.cfg`

*  modify the `base_url` value in `airflow.cfg` to this:
  `base_url = http://localhost:8081/user/my/proxy/8080/`

* from the folder with your virtual environment, run

  `airflow api-server`

* navigate to `http://localhost:8081/user/my/proxy/8080`, see what happens:)

* play around `base_url` in `airflow.cfg` and the `rewrite` directive in `nginx.conf`: you should get a working confniguration with `base_url` set to the value mentioned above and the `rewrite` directive turned OFF

## Test a standalone application

* create a virtual environment

* install dependencies from `requirements-standalone.txt`, choose any version of `FastAPI`

* modify nginx.conf to forward the requests to the port 8080

* run `docker-compose up`

* in `main.py`, set `root_path` to what you need

* from the folder with your virtual environment, run

  `uvicorn main:app --reload`

* navigate to `http://localhost:8081/user/my/proxy/8080/api/hello` (a regular route) and `http://localhost:8081/user/my/proxy/static/hello.txt`, see what happens:)

* play around `root_path` in `main.py` and the `rewrite` directive in `nginx.conf`, both routes from above should return 200:

  * for the newer `FastAPI` versions (corresponding to Airflow), the working configuration should be achieved with `root_path = "/user/my/proxy/8080"` and the `rewrite` directive turned OFF

  * for the older `FastAPI` versions, the working configuration should be achieved with `root_path = "/user/my/proxy/8080"` and the `rewrite` directive turned ON
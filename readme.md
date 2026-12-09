docker build -t employee-app:v1 .

docker images

minikube start --force

minikube image load employee-app:v1

kubectl apply -f kubernetes/namespace.yaml

kubectl apply -f kubernetes/secret.yaml

kubectl apply -f kubernetes/mysql-pvc.yaml

kubectl apply -f kubernetes/mysql-deployment.yaml

kubectl apply -f kubernetes/mysql-service.yaml

kubectl exec -it deployment/mysql -n employee-project --mysql -uroot -p

# "MyStrongPass123"

use employee_db;

create table employees(id int auto_increment primary key,
name varchar(100),salary decimal(10,2));

show tables;

Exit

kubectl apply -f kubernetes/flask-deployment.yaml

kubectl apply -f kubernetes/flask-service.yaml

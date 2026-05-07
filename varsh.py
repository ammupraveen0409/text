create table sales (order_id int,product_name varchar(50),category varchar(50),
quantity int,price int,order_date date,customer_id int);

insert into sales values(101,'laptop','electronics',2,50000,'2025-02-12',1001),
(102,'laptop','electronics',5,85000,'2025-06-19',1002),
(103,'phone','electronics',9,35000,'2025-04-25',1003),
(104,'shoes','fashion',6,25000,'2025-08-27',1004),
(105,'moues','electronics',6,54000,'2025-03-22',1005),
(106,'computer','electronics',3,70000,'2025-09-16',1006),
(107,'keyboard','electronics',5,55000,'2025-09-12',1007),
(108,'Fan','electronics',9,68000,'2025-12-19',1008),
(109,'moues','electronics',7,45000,'2025-10-10',1009),
(110,'computer','electronics',3,90000,'2025-03-27',1010);

select*from sales

--total revenue
select sum (quantity*price)as 
total_revenue from sales;

--top selling prduct
select product_name,sum(quantity)as total_quantity
from sales 
group by product_name 
order by total_quantity desc;

--monthly sales trend
select MONTH(order_date)as month,
sum(quantity*price)as month_revenue
from sales group by month(order_date)
order by month;

--sales by category
select category,sum(quantity*price) as revenue
from sales group by category;

--top customers
select customer_id, sum(quantity*price)as total_spent
from sales
group by customer_id
order by total_spent desc;

--high revenue order
select top 1*,(quantity * price)as revenue
from sales
order by revenue desc;

--customer with high spent
select customer_id,sum(quantity*price)AS total_spent
from sales
group by customer_id
having sum (quantity*price)>300000;

--count of order
select category,count(*)as toatl_order
from sales
group by category;

--avg price by product
select product_name,avg(price)as avg_price
from sales
group by product_name;

--lastest order--
select top 3* from sales order by order_date desc;
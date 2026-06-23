import pandas as pd

customers  = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_customers_dataset.csv",encoding="latin1")
geolocation = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_geolocation_dataset.csv")
order_items = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_order_items_dataset.csv")
payments = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_order_payments_dataset.csv")
reviews = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_order_reviews_dataset.csv")
orders = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_orders_dataset.csv")
products = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_products_dataset.csv")
sellers = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\olist_sellers_dataset.csv")
category_translation = pd.read_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\product_category_name_translation.csv")


print(orders.columns.tolist())
print(orders['order_delivered_customer_date'].isnull().sum())
print(orders['order_status'].value_counts())
print(orders.isnull().sum())
print(orders.dtypes)
orders['order_purchase_timestamp']=pd.to_datetime(orders['order_purchase_timestamp'])
orders['order_approved_at']=pd.to_datetime(orders['order_approved_at'])

orders['order_delivered_carrier_date']=pd.to_datetime(orders['order_delivered_carrier_date'])

orders['order_delivered_customer_date']=pd.to_datetime(orders['order_delivered_customer_date'])
orders['order_estimated_delivery_date']=pd.to_datetime(orders['order_estimated_delivery_date'])

print(orders.dtypes)
print(orders.columns.tolist())
print(customers.dtypes)
print(payments.dtypes)
print(payments.columns.tolist())
print(payments.head(3))


print(order_items.dtypes)
print(order_items.columns.tolist())

print(order_items.head(3))
order_items['shipping_limit_date']=pd.to_datetime(order_items['shipping_limit_date'])
print(order_items.dtypes)
print(order_items.isnull().sum())
orders_merged= pd.merge(orders, order_items, on='order_id', how='inner')
print(orders_merged.head(3))
print(orders_merged.columns.tolist())

print(orders.shape)
print(order_items.shape)
print(orders_merged.shape)

print(customers.dtypes)
print(products.dtypes)

print(payments.dtypes)
print(sellers.dtypes)
print(geolocation.dtypes)
print(orders_merged.dtypes)
customers_merged= pd.merge(orders_merged, customers, on='customer_id', how='left')
print(customers_merged.dtypes)
payments_agg = payments.groupby('order_id').agg(
    payment_value=('payment_value', 'sum'),
    payment_installments=('payment_installments', 'max'),
    payment_type=('payment_type', 'first')
).reset_index()
products_merged=pd.merge(customers_merged, products, on='product_id', how='left')
master = pd.merge(products_merged, payments_agg, on='order_id', how='left')
master = pd.merge(master, reviews, on='order_id', how='left')
print(master.shape)

print(reviews['order_id'].duplicated().sum())

print(reviews.dtypes)
sort=reviews.sort_values('review_answer_timestamp').drop_duplicates('order_id',keep='last')
print(sort)
merge1=pd.merge(products_merged,payments_agg,on='order_id',how='left')
merge_final=pd.merge(merge1,sort,on='order_id',how='left')
print(merge_final.dtypes)
print(merge_final.shape[0])
print(merge_final)

merge_final['late_orders']=merge_final['order_delivered_customer_date']>merge_final['order_estimated_delivery_date']
print(merge_final['late_orders'])
qs_1=merge_final.groupby('late_orders')['review_score'].mean()
print(qs_1)

import matplotlib.pyplot as plt
plt.xlabel('Late Delivery (True/False)')
plt.ylabel('Average Review Score')
plt.title('Does Late Delivery Hurt Review Scores?')
qs_1.plot(kind='bar')
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\late delivery vs review scores.png", dpi=150, bbox_inches='tight')
plt.show()

print(merge_final.dtypes)
merge_final['delivery_days'] = (merge_final['order_delivered_customer_date'] - merge_final['order_purchase_timestamp']).dt.days
qs_2=merge_final.groupby('customer_state').agg(total_revenue=('payment_value', 'sum'),
    avg_delivery_time=('delivery_days', 'mean'))
print(qs_2)

plt.xlabel('State')
plt.ylabel('Total Revenue')
plt.title('Total Revenue by State')
qs_2['total_revenue'].plot(kind='bar')
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\Total revenue.png", dpi=150, bbox_inches='tight')
plt.show()

plt.xlabel('Customer State')
plt.ylabel('Average Delivery Time')
plt.title('Delivery Time wrt States')
qs_2['avg_delivery_time'].plot(kind='bar')
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\Delivery Time wrt States.png", dpi=150, bbox_inches='tight')

plt.show()
merge_final.to_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\cleaned_final_file.csv", index=False)
print("CSV saved!")

qs_3 = merge_final.groupby('product_category_name').agg(
    total_revenue=('payment_value', 'sum'),
    avg_review_score=('review_score', 'mean')
)
print(qs_3)


# Top 10 categories by revenue
top_revenue = qs_3.sort_values('total_revenue', ascending=False).head(10)
top_revenue['total_revenue'].plot(kind='barh')
plt.xlabel('Total Revenue')
plt.ylabel('Product Category')
plt.title('Top 10 Categories by Revenue')
plt.gca().invert_yaxis()
plt.show()

# Bottom 10 categories by review score (worst-rated)
worst_reviews = qs_3.sort_values('avg_review_score', ascending=True).head(10)
worst_reviews['avg_review_score'].plot(kind='barh')
plt.xlabel('Average Review Score')
plt.ylabel('Product Category')
plt.title('Bottom 10 Categories by Review Score')
plt.show()



qs_4=merge_final.groupby('payment_type').agg(Total_payment_Type=('payment_type','count'),
                                             Total_Payment_Value=('payment_value','sum')).sort_values('Total_payment_Type',ascending=False)
print(qs_4)
plt.figure()

plt.title('Count of orders by payment type')
qs_4['Total_payment_Type'].plot(kind='pie',autopct='%1.1f%%')
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\Count of orders by payment type.png", dpi=150, bbox_inches='tight')

plt.show()
# merge_final.to_csv(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\cleaned_final_file.csv", index=False)
# print("CSV saved!")
plt.figure()
plt.xlabel('Payment Type')
plt.ylabel('Payment Value ')
plt.title('Total payment value by payment type')
qs_4['Total_Payment_Value'].plot(kind='bar')
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\Count of orders by payment type.png", dpi=150, bbox_inches='tight')

plt.show()


qs_5=merge_final.groupby('seller_id').agg(
  Total_payment=('payment_value','sum'),
  Review_mean=('review_score','mean')
).sort_values('Total_payment',ascending=False).head(10)
print(qs_5)

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
plt.barh(qs_5.index, qs_5['Total_payment'], color='steelblue')
plt.title('Top 10 Sellers by Revenue')
plt.xlabel('Total Revenue')
plt.ylabel('Seller ID')
plt.gca().invert_yaxis()

plt.subplot(1, 2, 2)
plt.barh(qs_5.index, qs_5['Review_mean'], color='coral')
plt.title('Review Scores of Top 10 Sellers')
plt.xlabel('Avg Review Score')
plt.xlim(3, 4.5)  # zoom in to show differences
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig(r"C:\Users\HP\OneDrive - Higher Education Commission\Desktop\python\superstore dataset files\Top 10 Sellers.png", dpi=150, bbox_inches='tight')
plt.show()
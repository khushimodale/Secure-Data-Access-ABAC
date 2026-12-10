

data_tables = {

    "sales_data": {
        "table_name": "sales_data",
        "tenant_id": "Tenant_A",
        "sensitivity": 1,
        "department": "Analytics",
        "records": [
            {"sale_id": 101, "amount": 5000},
            {"sale_id": 102, "amount": 7500}
        ]
    },

    "customer_data": {
        "table_name": "customer_data",
        "tenant_id": "Tenant_A",
        "sensitivity": 3,
        "department": "Management",
        "records": [
            {"customer_id": 201, "name": "Customer A"},
            {"customer_id": 202, "name": "Customer B"}
        ]
    },

    "employee_data": {
        "table_name": "employee_data",
        "tenant_id": "Tenant_B",
        "sensitivity": 1,
        "department": "External",
        "records": [
            {"employee_id": 301, "department": "HR"},
            {"employee_id": 302, "department": "Finance"}
        ]
    }
}


def get_table(table_name):
    return data_tables.get(table_name)

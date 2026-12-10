# Secure Data Access Layer using ABAC

from users import get_user
from data import get_table
from policies import evaluate_access
from audit import log_access


def access_request():

    print("\n====================================")
    print("  SECURE DATA ACCESS LAYER - ABAC")
    print("====================================")

    # Display available users
    print("\nAvailable Users:")
    print("1. analyst_01")
    print("2. manager_01")
    print("3. partner_01")

    user_choice = input("\nSelect User (1-3): ")

    user_list = {
        "1": "analyst_01",
        "2": "manager_01",
        "3": "partner_01"
    }

    user_id = user_list.get(user_choice)

    if not user_id:
        print("Invalid user selection!")
        return

    user = get_user(user_id)

    # Display available resources
    print("\nAvailable Data Tables:")
    print("1. sales_data")
    print("2. customer_data")
    print("3. employee_data")

    table_choice = input("\nSelect Table (1-3): ")

    table_list = {
        "1": "sales_data",
        "2": "customer_data",
        "3": "employee_data"
    }

    table_name = table_list.get(table_choice)

    if not table_name:
        print("Invalid table selection!")
        return

    resource = get_table(table_name)

    # Select action
    print("\nAvailable Actions:")
    print("1. Read")
    print("2. Write")
    print("3. Delete")

    action_choice = input("\nSelect Action (1-3): ")

    action_list = {
        "1": "read",
        "2": "write",
        "3": "delete"
    }

    action = action_list.get(action_choice)

    if not action:
        print("Invalid action selection!")
        return

    # Environment attributes
    environment = {
        "purpose": input("\nEnter purpose (analytics): ").strip().lower()
    }

    # Evaluate ABAC policy
    allowed, reason = evaluate_access(
        user, resource, action, environment
    )
    # Save access decision in audit log
    log_access(
        user,
        resource,
        action,
        environment,
        allowed,
        reason
    )

    # Display decision
    print("\n========== ACCESS DECISION ==========")

    print("User:", user_id)
    print("Resource:", table_name)
    print("Action:", action)

    if allowed:
        print("Decision: ALLOW")
        print("Reason:", reason)

        print("\nData Records:")
        for record in resource["records"]:
            print(record)

    else:
        print("Decision: DENY")
        print("Reason:", reason)

    print("====================================")


# Main program loop
while True:

    access_request()

    again = input("\nCheck another request? (yes/no): ")

    if again.strip().lower() != "yes":
        print("\nThank you for using ABAC System!")
        break

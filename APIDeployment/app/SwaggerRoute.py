@customer_bp.route("/", methods=["GET"])
def get_customers():
    """
    Get all customers
    ---
    tags:
      - Customers
    responses:
      200:
        description: Returns all customers
    """
    return customer_schema.dump(Customer.query.all(), many=True)
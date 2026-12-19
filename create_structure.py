from pathlib import Path

# Create everything inside the currently opened QuickKirana folder
ROOT = Path(".")

files = [
    # Frontend main pages
    "frontend/index.html",
    "frontend/login.html",
    "frontend/register.html",
    "frontend/products.html",
    "frontend/product-details.html",
    "frontend/cart.html",
    "frontend/checkout.html",
    "frontend/order-confirmation.html",

    # Customer pages
    "frontend/customer/dashboard.html",
    "frontend/customer/categories.html",
    "frontend/customer/subcategories.html",
    "frontend/customer/monthly-list.html",
    "frontend/customer/track-order.html",
    "frontend/customer/feedback.html",
    "frontend/customer/profile.html",

    # Admin pages
    "frontend/admin/dashboard.html",
    "frontend/admin/manage-category.html",
    "frontend/admin/manage-subcategory.html",
    "frontend/admin/manage-products.html",
    "frontend/admin/manage-offers.html",
    "frontend/admin/manage-orders.html",
    "frontend/admin/manage-payment.html",
    "frontend/admin/manage-feedback.html",
    "frontend/admin/manage-delivery-person.html",
    "frontend/admin/manage-users.html",
    "frontend/admin/reports.html",

    # Delivery pages
    "frontend/delivery/dashboard.html",
    "frontend/delivery/assigned-orders.html",
    "frontend/delivery/cod-payment.html",
    "frontend/delivery/update-status.html",
    "frontend/delivery/history.html",
    "frontend/delivery/profile.html",

    # CSS files
    "frontend/css/style.css",
    "frontend/css/admin.css",
    "frontend/css/customer.css",
    "frontend/css/delivery.css",

    # JavaScript files
    "frontend/js/main.js",
    "frontend/js/auth.js",
    "frontend/js/cart.js",
    "frontend/js/reorder.js",
    "frontend/js/monthly-list.js",
    "frontend/js/budget-tracker.js",
    "frontend/js/admin.js",
    "frontend/js/delivery.js",

    # Assets
    "frontend/assets/images/.gitkeep",
    "frontend/assets/icons/.gitkeep",

    # Backend
    "backend/app.py",
    "backend/config.py",
    "backend/requirements.txt",

    # Database
    "backend/database/db_connection.py",
    "backend/database/schema.sql",

    # Models
    "backend/models/user_model.py",
    "backend/models/admin_model.py",
    "backend/models/category_model.py",
    "backend/models/subcategory_model.py",
    "backend/models/product_model.py",
    "backend/models/offer_model.py",
    "backend/models/order_model.py",
    "backend/models/payment_model.py",
    "backend/models/feedback_model.py",
    "backend/models/delivery_person_model.py",
    "backend/models/monthly_list_model.py",

    # Routes
    "backend/routes/auth_routes.py",
    "backend/routes/admin_routes.py",
    "backend/routes/customer_routes.py",
    "backend/routes/visitor_routes.py",
    "backend/routes/delivery_routes.py",
    "backend/routes/report_routes.py",

    # Controllers
    "backend/controllers/auth_controller.py",
    "backend/controllers/admin_controller.py",
    "backend/controllers/customer_controller.py",
    "backend/controllers/delivery_controller.py",
    "backend/controllers/visitor_controller.py",

    # Utilities
    "backend/utils/auth_helper.py",
    "backend/utils/reorder_helper.py",
    "backend/utils/budget_helper.py",

    # Documentation
    "docs/DFD_Context_Level.png",
    "docs/DFD_Level1_Admin.png",
    "docs/DFD_Level1_Customer.png",
    "docs/DFD_Level1_Visitor.png",
    "docs/DFD_Level1_DeliveryPerson.png",
    "docs/DFD_Level2_ManageProduct.png",
    "docs/DFD_Level2_ManageUser.png",
    "docs/DFD_Level2_ViewOrder.png",
    "docs/QuickKirana_WordFile.docx",

    # Main README
    "README.md",
]

for filename in files:
    path = ROOT / filename
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.touch()
        print("Created:", filename)
    else:
        print("Already exists:", filename)

print("\nQuickKirana folder structure created successfully!")
print("Existing files have not been overwritten.")
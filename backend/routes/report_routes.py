from flask import Blueprint, render_template
from controllers.admin_controller import get_reports, get_dashboard_stats
from utils.auth_helper import role_required

report_bp = Blueprint("report", __name__, url_prefix="/reports")


@report_bp.route("/sales")
@role_required("Admin")
def sales_report():
    return render_template("admin/reports.html",
                           monthly=get_reports(),
                           stats=get_dashboard_stats())
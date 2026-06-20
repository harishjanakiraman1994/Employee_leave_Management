import streamlit as st  # type: ignore
import requests  # type: ignore
import pandas as pd  # type: ignore

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Leave Management",
    layout="wide"
)

menu = st.sidebar.radio(
    "Navigation",
    [
        "Employee Dashboard",
        "Manager Dashboard",
        "Leave Statistics"
    ]
)

# ==========================
# EMPLOYEE DASHBOARD
# ==========================

if menu == "Employee Dashboard":

    st.title("Employee Dashboard")

    employees = requests.get(
        f"{API}/employees"
    ).json()

    emp_dict = {
        e["name"]:e["id"]
        for e in employees
    }

    employee = st.selectbox(
        "Employee",
        list(emp_dict.keys())
    )

    start = st.date_input("Start Date")
    end = st.date_input("End Date")

    reason = st.text_area("Reason")

    if st.button("Apply Leave"):

        payload = {
            "employee_id": emp_dict[employee],
            "start_date": str(start),
            "end_date": str(end),
            "reason": reason
        }

        requests.post(
            f"{API}/apply_leave",
            json=payload
        )

        st.success(
            "Leave Applied Successfully"
        )

# ==========================
# MANAGER DASHBOARD
# ==========================

elif menu == "Manager Dashboard":

    st.title("Manager Approval Dashboard")

    leaves = requests.get(
        f"{API}/leave_history"
    ).json()

    df = pd.DataFrame(leaves)

    if df.empty:
        st.warning("No leave requests found")
    else:
        pending = df[df["status"] == "Pending"]
        st.dataframe(pending)

        leave_id = st.number_input(
            "Leave ID",
            min_value=1
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Approve"):
                requests.put(
                    f"{API}/approve/{leave_id}"
                )
                st.success("Approved")

        with col2:
            if st.button("Reject"):
                requests.put(
                    f"{API}/reject/{leave_id}"
                )
                st.success("Rejected")

# ==========================
# STATISTICS
# ==========================

else:

    st.title("Leave Analytics")

    leaves = requests.get(
        f"{API}/leave_history"
    ).json()

    df = pd.DataFrame(leaves)

    st.dataframe(df)

    if df.empty:
        st.warning("No leave data available")
    else:
        status_counts = df["status"].value_counts()
        st.bar_chart(status_counts)
    
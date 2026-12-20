import streamlit as st
import requests

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="CyberGuard Scanner", layout="wide")
st.title("CyberGuard – Website Security Scanner")
st.caption("Safe, passive security assessment for authorized websites only.")

tab_scan, tab_history = st.tabs(["New Assessment", "Assessment History"])

with tab_scan:
    target_url = st.text_input("Target Website URL", placeholder="https://example.com")
    authorized = st.checkbox("I confirm I own or am authorized to assess this target.")

    if st.button("Run Safe Assessment", type="primary"):
        if not target_url:
            st.warning("Please enter a website URL.")
        elif not authorized:
            st.error("Please confirm authorization before starting the scan.")
        else:
            with st.spinner("Running TLS and security header checks..."):
                resp = requests.post(
                    f"{API_BASE}/scan",
                    json={"url": target_url, "authorized": authorized},
                )
            if resp.status_code == 200:
                data = resp.json()
                st.success(f"Assessment complete! Scan ID: #{data['scan_id']}")
                st.metric("Security Score", f"{data['overall_score']} / 100")

                for f in data["findings"]:
                    sev = f["severity"]
                    color = {"High": "🔴", "Medium": "🟠", "Low": "🟡", "Info": "🔵"}.get(sev, "⚪")
                    with st.expander(f"{color} [{sev}] {f['check']}"):
                        st.write(f"**Description:** {f['description']}")
                        st.write(f"**Remediation:** {f['remediation']}")

                pdf_resp = requests.get(f"{API_BASE}/report/{data['scan_id']}")
                if pdf_resp.status_code == 200:
                    st.download_button(
                        label="Download PDF Report",
                        data=pdf_resp.content,
                        file_name=f"cyberguard_report_{data['scan_id']}.pdf",
                        mime="application/pdf",
                    )
            else:
                st.error(resp.json().get("detail", "Scan failed."))

with tab_history:
    if st.button("Refresh History"):
        st.rerun()
    hist_resp = requests.get(f"{API_BASE}/history")
    if hist_resp.status_code == 200:
        history = hist_resp.json()
        if not history:
            st.info("No assessments recorded yet.")
        else:
            for row in history:
                col1, col2, col3, col4 = st.columns([3, 2, 1, 2])
                col1.write(f"**{row['target_url']}**")
                col2.write(row["scan_date"])
                col3.write(f"**{row['overall_score']}/100**")
                pdf_resp = requests.get(f"{API_BASE}/report/{row['id']}")
                if pdf_resp.status_code == 200:
                    col4.download_button(
                        label="PDF",
                        data=pdf_resp.content,
                        file_name=f"cyberguard_report_{row['id']}.pdf",
                        mime="application/pdf",
                        key=f"dl_{row['id']}",
                    )
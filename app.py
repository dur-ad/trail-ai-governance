import json
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="TRAIL | AI Governance", page_icon="🧭", layout="wide")

st.markdown("""
<style>
.stApp{background:#F6F8FA}
[data-testid="stSidebar"]{background:#14263D}
[data-testid="stSidebar"] *{color:#F4F7FA!important}
.hero{background:linear-gradient(115deg,#14263D,#244C60);padding:1.6rem 1.8rem;border-radius:14px;color:white;margin-bottom:1rem}
.hero p{color:#D7E5E9;margin-bottom:0}
div[data-testid="stMetric"]{background:white;border:1px solid #E4EAF0;padding:14px;border-radius:12px}
</style>
""", unsafe_allow_html=True)

SEED_SYSTEMS = [
    {"id":"AI-001","name":"Recruitment CV Screening","purpose":"Prioritises job applications for recruiter review","owner":"People Operations","provider":"TalentSort Ltd","domain":"Employment","users":"Job applicants and recruiters","data":"CVs, employment history, qualifications","autonomy":"Supports human decisions","oversight":"Recruiter reviews every shortlist","status":"In production"},
    {"id":"AI-002","name":"Customer Service Assistant","purpose":"Answers routine customer questions using approved help content","owner":"Customer Experience","provider":"In-house","domain":"Customer service","users":"Customers","data":"Support messages and account metadata","autonomy":"Generates content or interacts with people","oversight":"Escalation to human support","status":"Pilot"},
    {"id":"AI-003","name":"Predictive Maintenance","purpose":"Forecasts equipment maintenance needs from sensor data","owner":"Operations","provider":"Industrial Analytics Co","domain":"Industrial operations","users":"Maintenance engineers","data":"Machine telemetry","autonomy":"Provides recommendations or content","oversight":"Engineer approves maintenance actions","status":"In production"},
    {"id":"AI-004","name":"Credit Risk Assessment","purpose":"Supports assessment of consumer credit applications","owner":"Risk","provider":"FinScore Systems","domain":"Finance / credit","users":"Credit applicants and analysts","data":"Financial and identity data","autonomy":"Supports human decisions","oversight":"Analyst reviews flagged cases","status":"In production"},
]
CONTROLS = [
    ("Governance policy and objectives","AI management-system governance"),
    ("Roles, responsibilities and accountability","Accountability and oversight"),
    ("AI risk assessment and treatment","Risk management"),
    ("Data quality and data governance","Data governance"),
    ("Technical documentation and records","Documentation"),
    ("Human oversight arrangements","Human oversight"),
    ("Transparency and user information","Transparency"),
    ("Monitoring, incidents and corrective action","Monitoring and improvement"),
]

if "systems" not in st.session_state: st.session_state.systems = SEED_SYSTEMS.copy()
if "evidence" not in st.session_state:
    st.session_state.evidence = [
        {"title":"AI use policy","system":"All systems","control":"Governance policy and objectives","owner":"Governance team","status":"Provided","source":"Demo record","date":str(date.today())},
        {"title":"Recruiter review procedure","system":"Recruitment CV Screening","control":"Human oversight arrangements","owner":"People Operations","status":"Needs review","source":"Demo record","date":str(date.today())},
    ]
if "assessments" not in st.session_state: st.session_state.assessments = {}

def screen_risk(context, impact, autonomy, sensitive):
    high_context = context in ["Employment","Education","Finance / credit","Essential services","Law enforcement","Migration"]
    if high_context:
        return "High-risk candidate", "This use context warrants detailed assessment against the applicable legal criteria. This is a screening flag, not a legal classification."
    if autonomy == "Generates content or interacts with people":
        return "Transparency review", "Check whether transparency or disclosure obligations apply to this interaction or generated content."
    if impact in ["Significant","Severe"] or sensitive == "Yes":
        return "Enhanced review needed", "The stated impact or data use warrants deeper risk, privacy and governance review."
    return "Initial screening: lower concern", "No high-risk trigger was selected in this simplified intake. This does not establish that the system is outside regulatory scope."

with st.sidebar:
    st.markdown("## 🧭 TRAIL")
    st.caption("A clearer path to AI governance.")
    page = st.radio("WORKSPACE",["Overview","AI inventory","Risk assessment","Control review","Evidence register","Reports"])
    st.divider()
    st.markdown("**Northstar Group**")
    st.caption("Illustrative demo workspace")

if page == "Overview":
    st.markdown('<div class="hero"><h1>AI governance, made traceable.</h1><p>Bring AI systems, risks, controls and evidence into one accountable workflow.</p></div>',unsafe_allow_html=True)
    systems=st.session_state.systems
    a,b,c,d=st.columns(4)
    a.metric("AI systems",len(systems))
    b.metric("High-risk candidates",sum(s["domain"] in ["Employment","Education","Finance / credit","Essential services"] for s in systems))
    c.metric("Evidence records",len(st.session_state.evidence))
    d.metric("Assessments completed",len(st.session_state.assessments))
    left,right=st.columns([1.2,1])
    with left:
        st.subheader("AI system portfolio")
        df=pd.DataFrame(systems)
        st.dataframe(df[["name","domain","status","owner"]],use_container_width=True,hide_index=True)
        st.bar_chart(df["domain"].value_counts())
    with right:
        st.subheader("Priority actions")
        st.warning("Validate the classification of employment- and credit-related systems with a qualified reviewer.")
        st.info("Assign an accountable owner and document the intended purpose of every AI system.")
        st.info("Link control conclusions to verifiable evidence and record who reviewed it.")
        st.caption("This demo does not calculate an ISO certification or compliance score.")

elif page == "AI inventory":
    st.title("AI system inventory")
    st.caption("A structured register of AI systems in scope.")
    with st.expander("＋ Register a new AI system"):
        with st.form("new_system"):
            name=st.text_input("AI system name")
            purpose=st.text_area("Intended purpose")
            owner=st.text_input("Accountable owner / team")
            provider=st.text_input("Provider or developer")
            domain=st.selectbox("Use context",["General","Employment","Education","Finance / credit","Essential services","Healthcare","Customer service","Industrial operations","Other"])
            users=st.text_input("People affected")
            data=st.text_input("Data processed")
            autonomy=st.selectbox("System role",["Provides recommendations or content","Supports human decisions","Makes decisions without routine human review","Generates content or interacts with people"])
            oversight=st.text_input("Human oversight arrangements")
            submit=st.form_submit_button("Add to inventory",type="primary")
            if submit:
                if not name.strip() or not purpose.strip(): st.error("Enter a system name and intended purpose.")
                else:
                    st.session_state.systems.append({"id":f"AI-{len(st.session_state.systems)+1:03d}","name":name,"purpose":purpose,"owner":owner or "Unassigned","provider":provider or "Not recorded","domain":domain,"users":users or "Not recorded","data":data or "Not recorded","autonomy":autonomy,"oversight":oversight or "Not recorded","status":"Under review"})
                    st.success("System added.")
                    st.rerun()
    for s in st.session_state.systems:
        with st.expander(f'{s["id"]} · {s["name"]}'):
            x,y=st.columns(2)
            with x:
                st.write("**Purpose:**",s["purpose"])
                st.write("**Owner:**",s["owner"])
                st.write("**Provider:**",s["provider"])
                st.write("**Context:**",s["domain"])
            with y:
                st.write("**People affected:**",s["users"])
                st.write("**Data:**",s["data"])
                st.write("**System role:**",s["autonomy"])
                st.write("**Human oversight:**",s["oversight"])

elif page == "Risk assessment":
    st.title("Preliminary AI risk assessment")
    st.caption("Guided intake to identify matters requiring closer review.")
    names=[s["name"] for s in st.session_state.systems]
    selected=st.selectbox("AI system",names)
    system=next(s for s in st.session_state.systems if s["name"]==selected)
    with st.form("risk_form"):
        st.write("**Purpose:**",system["purpose"])
        contexts=["General","Employment","Education","Finance / credit","Essential services","Healthcare","Customer service","Industrial operations","Law enforcement","Migration"]
        context=st.selectbox("Primary use context",contexts,index=contexts.index(system["domain"]) if system["domain"] in contexts else 0)
        impact=st.selectbox("Potential impact on people",["Low","Moderate","Significant","Severe"])
        autonomy=st.selectbox("System role",["Provides recommendations or content","Supports human decisions","Makes decisions without routine human review","Generates content or interacts with people"])
        sensitive=st.radio("Sensitive / special-category personal data?",["No","Yes","Unknown"],horizontal=True)
        oversight=st.text_area("Human oversight and escalation arrangements")
        submit=st.form_submit_button("Run preliminary screening",type="primary")
        if submit:
            result,rationale=screen_risk(context,impact,autonomy,sensitive)
            st.session_state.assessments[selected]={"result":result,"rationale":rationale,"context":context,"impact":impact,"autonomy":autonomy,"sensitive_data":sensitive,"oversight":oversight,"date":str(date.today())}
    if selected in st.session_state.assessments:
        r=st.session_state.assessments[selected]
        st.divider()
        st.subheader("Screening result")
        st.warning(r["result"])
        st.write(r["rationale"])
        st.json(r)
        st.info("A qualified reviewer must verify intended purpose, deployment context, applicable exclusions, provider/deployer role and current legal requirements. This tool does not make a definitive legal classification.")

elif page == "Control review":
    st.title("Governance control review")
    st.caption("Illustrative control themes. Confirm applicability and exact requirements against authoritative standards and legislation.")
    selected=st.selectbox("System",["All systems"]+[s["name"] for s in st.session_state.systems])
    rows=[]
    for s in st.session_state.systems:
        if selected!="All systems" and s["name"]!=selected: continue
        for control,theme in CONTROLS:
            ev=[e for e in st.session_state.evidence if e["system"] in ["All systems",s["name"]] and e["control"]==control and e["status"]=="Provided"]
            rows.append({"AI system":s["name"],"Control area":control,"Theme":theme,"Evidence status":"Evidence recorded" if ev else "Not assessed","Evidence records":len(ev)})
    df=pd.DataFrame(rows)
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.caption("‘Not assessed’ does not mean non-compliant. Evidence records must be reviewed before a control can be considered implemented.")
    st.download_button("Download control register (CSV)",df.to_csv(index=False).encode(), "trail_control_register.csv","text/csv")

elif page == "Evidence register":
    st.title("Evidence register")
    st.caption("Track evidence ownership, provenance and review status.")
    with st.expander("＋ Add evidence record"):
        with st.form("evidence_form"):
            title=st.text_input("Evidence title")
            system=st.selectbox("AI system",["All systems"]+[s["name"] for s in st.session_state.systems])
            control=st.selectbox("Related control",[x[0] for x in CONTROLS])
            owner=st.text_input("Evidence owner")
            status=st.selectbox("Status",["Provided","Needs review","Requested","Expired"])
            source=st.text_input("Source / location reference (no secrets)")
            submit=st.form_submit_button("Save evidence",type="primary")
            if submit:
                if not title.strip(): st.error("Enter an evidence title.")
                else:
                    st.session_state.evidence.append({"title":title,"system":system,"control":control,"owner":owner or "Unassigned","status":status,"source":source or "Not recorded","date":str(date.today())})
                    st.success("Evidence record added.")
                    st.rerun()
    st.dataframe(pd.DataFrame(st.session_state.evidence),use_container_width=True,hide_index=True)
    st.caption("An evidence-register entry is metadata, not proof. Store source documents in an approved repository and verify authenticity and currency.")

elif page == "Reports":
    st.title("Governance report")
    st.caption("Generate an illustrative summary for human review.")
    selected=st.selectbox("Scope",["All systems"]+[s["name"] for s in st.session_state.systems])
    chosen=st.session_state.systems if selected=="All systems" else [s for s in st.session_state.systems if s["name"]==selected]
    report={"organisation":"Northstar Group (demo)","generated_on":str(date.today()),"notice":"Illustrative working document. Not legal advice, certification, or a definitive EU AI Act classification.","systems":[]}
    for s in chosen:
        report["systems"].append({"system":s,"preliminary_assessment":st.session_state.assessments.get(s["name"],"Not assessed"),"evidence":[e for e in st.session_state.evidence if e["system"] in ["All systems",s["name"]]],"review_actions":["Confirm regulatory scope and provider/deployer role","Validate risk classification with a qualified reviewer","Assign owners to applicable controls","Collect and verify supporting evidence","Record approval, review date and change history"]})
    st.json(report)
    st.download_button("Download governance report (JSON)",json.dumps(report,indent=2,ensure_ascii=False),"trail_governance_report.json","application/json",type="primary")
    st.download_button("Download inventory (CSV)",pd.DataFrame(chosen).to_csv(index=False).encode(),"trail_ai_inventory.csv","text/csv")

st.divider()
st.caption("TRAIL demo · Traceable AI governance. Sample records are illustrative. Regulatory mappings require expert validation. TRAIL does not provide legal advice, certify organisations or guarantee compliance.")

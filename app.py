import streamlit as st
from investigations.inquiry_manager import InquiryManager
import uuid, random

valid_types = [
    "CAMT053Statement",
    "CAMT054DebitCreditNotification",
    "CAMT056Investigation",
    "PACS008CreditTransfer",
    "PACS004Return"
]
required_fields = {
    "CAMT053Statement": ["message_id", "transaction_id", "original_message", "status"],
    "CAMT054DebitCreditNotification": ["message_id", "transaction_id", "original_message", "status"],
    "CAMT056Investigation": ["message_id", "transaction_id", "investigation_reason", "status"],
    "PACS008CreditTransfer": ["message_id", "transaction_id", "original_message", "status"],
    "PACS004Return": ["message_id", "transaction_id", "original_message", "status"]
}
predefined_statuses = [
    "Received",
    "In Progress",
    "Awaiting Information",
    "Completed",
    "Rejected",
    "Cancelled"
]
auto_defaults = {
    "message_id": lambda: f"MSG-{uuid.uuid4().hex[:8]}",
    "transaction_id": lambda: f"TRN-{uuid.uuid4().hex[:8]}",
    "original_message": lambda: f"Sample message {random.randint(1000,9999)}",
    "investigation_reason": lambda: random.choice(["Payment delay", "Missing funds", "Duplicate transaction", "Cancel payment"]),
    "status": lambda: random.choice(predefined_statuses)
}

# Real-life sample data for each type
real_samples = {
    "CAMT053Statement": '''<Document>
  <BkToCstmrStmt>
    <GrpHdr>
      <MsgId>MSG-12345678</MsgId>
      <CreDtTm>2025-08-17T09:00:00</CreDtTm>
    </GrpHdr>
    <Stmt>
      <Id>TRN-87654321</Id>
      <Acct>
        <Id>ACC-12345</Id>
        <Ccy>EUR</Ccy>
      </Acct>
      <Bal>
        <Tp><CdOrPrtry><Cd>OPBD</Cd></CdOrPrtry></Tp>
        <Amt>10000.00</Amt>
      </Bal>
      <Bal>
        <Tp><CdOrPrtry><Cd>CLBD</Cd></CdOrPrtry></Tp>
        <Amt>12000.00</Amt>
      </Bal>
      <Txs>
        <Ntry>
          <Amt>2000.00</Amt>
          <CdtDbtInd>CRDT</CdtDbtInd>
          <BkTxCd><Domn><Fmly><SubFmlyCd>PMNT</SubFmlyCd></Fmly></Domn></BkTxCd>
        </Ntry>
      </Txs>
    </Stmt>
  </BkToCstmrStmt>
</Document>''',
    "CAMT054DebitCreditNotification": '''<Document>
  <BkToCstmrDbtCdtNtfctn>
    <GrpHdr>
      <MsgId>MSG-23456789</MsgId>
      <CreDtTm>2025-08-17T10:00:00</CreDtTm>
    </GrpHdr>
    <Ntfctn>
      <Id>TRN-98765432</Id>
      <Acct>
        <Id>ACC-67890</Id>
        <Ccy>USD</Ccy>
      </Acct>
      <Ntry>
        <Amt>500.00</Amt>
        <CdtDbtInd>DBIT</CdtDbtInd>
        <BkTxCd><Domn><Fmly><SubFmlyCd>PMNT</SubFmlyCd></Fmly></Domn></BkTxCd>
      </Ntry>
    </Ntfctn>
  </BkToCstmrDbtCdtNtfctn>
</Document>''',
    "CAMT056Investigation": '''<Document>
  <FIToFIPmtStsRpt>
    <GrpHdr>
      <MsgId>MSG-34567890</MsgId>
      <CreDtTm>2025-08-17T11:00:00</CreDtTm>
    </GrpHdr>
    <OrgnlGrpInfAndSts>
      <OrgnlMsgId>TRN-09876543</OrgnlMsgId>
      <OrgnlMsgNmId>camt.056.001.01</OrgnlMsgNmId>
      <TxInfAndSts>
        <Sts>PDNG</Sts>
        <Rsn>
          <Cd>MSFN</Cd>
          <Prtry>Missing funds</Prtry>
        </Rsn>
      </TxInfAndSts>
    </OrgnlGrpInfAndSts>
  </FIToFIPmtStsRpt>
</Document>''',
    "PACS008CreditTransfer": '''<Document>
  <FIToFICstmrCdtTrf>
    <GrpHdr>
      <MsgId>MSG-45678901</MsgId>
      <CreDtTm>2025-08-17T12:00:00</CreDtTm>
    </GrpHdr>
    <CdtTrfTxInf>
      <PmtId>
        <InstrId>TRN-10987654</InstrId>
      </PmtId>
      <Amt Ccy="EUR">2500.00</Amt>
      <Dbtr>
        <Nm>John Doe</Nm>
      </Dbtr>
      <Cdtr>
        <Nm>Jane Smith</Nm>
      </Cdtr>
      <RmtInf>
        <Ustrd>Invoice 12345</Ustrd>
      </RmtInf>
    </CdtTrfTxInf>
  </FIToFICstmrCdtTrf>
</Document>''',
    "PACS004Return": '''<Document>
  <FIToFIPmtRtr>
    <GrpHdr>
      <MsgId>MSG-56789012</MsgId>
      <CreDtTm>2025-08-17T13:00:00</CreDtTm>
    </GrpHdr>
    <RtrTxInf>
      <OrgnlInstrId>TRN-21098765</OrgnlInstrId>
      <Amt Ccy="GBP">5000.00</Amt>
      <RtrRsnInf>
        <Rsn>
          <Cd>COMP</Cd>
          <Prtry>Compliance issue</Prtry>
        </Rsn>
      </RtrRsnInf>
    </RtrTxInf>
  </FIToFIPmtRtr>
</Document>''',
    "SWIFT_MT103": '''{1:F01BANKBEBBAXXX0000000000}{2:I103BANKDEFFXXXXN}{4:
:20:REFERENCE12345
:23B:CRED
:32A:250817EUR2500,00
:50K:/1234567890
JOHN DOE
:59:/0987654321
JANE SMITH
:70:INVOICE 12345
:71A:OUR
-}'''
}

workflow_stages = [
    {"stage": "Receive", "desc": "Inquiry received and logged."},
    {"stage": "Acknowledge", "desc": "Inquiry acknowledged and assigned."},
    {"stage": "Investigate", "desc": "Investigation in progress."},
    {"stage": "Resolve", "desc": "Investigation completed and resolved."}
]

st.sidebar.title("Menu")
menu = st.sidebar.radio("Go to", ["Investigation Types & Samples", "Investigation Workflow"])

if menu == "Investigation Types & Samples":
    st.header("Investigation Types, Schemas & Real-life Samples")
    selected_type = st.selectbox("Select investigation type", valid_types)
    st.write(f"**Schema Fields:** {', '.join(required_fields[selected_type])}")
    st.subheader("Real-life XML Sample")
    st.code(real_samples[selected_type], language="xml")
    st.stop()

if menu == "Investigation Workflow":
    st.title("Payment Investigation Mobile Simulator")
    st.subheader("Investigation Workflow")
    for idx, step in enumerate(workflow_stages, 1):
        st.markdown(f"**{idx}. {step['stage']}**: {step['desc']}")

    investigation_type = st.selectbox("Select investigation type", valid_types)
    # Prepopulate fields with real-life sample data
    sample_data_map = {
        "CAMT053Statement": {
            "message_id": "MSG-12345678",
            "statement_date": "2025-08-17",
            "account_id": "ACC-12345",
            "opening_balance": 10000.00,
            "closing_balance": 12000.00,
            "currency": "EUR",
            "transactions": [{"amount": 2000.00, "type": "CRDT"}],
            "status": "Received"
        },
        "CAMT054DebitCreditNotification": {
            "message_id": "MSG-23456789",
            "account_id": "ACC-67890",
            "notification_date": "2025-08-17",
            "amount": 500.00,
            "currency": "USD",
            "transaction_type": "Debit",
            "related_transaction_id": "TRN-98765432",
            "status": "Completed"
        },
        "CAMT056Investigation": {
            "message_id": "MSG-34567890",
            "transaction_id": "TRN-09876543",
            "investigation_reason": "Missing funds",
            "original_message": "<Document><FIToFIPmtStsRpt>...</FIToFIPmtStsRpt></Document>",
            "status": "In Progress"
        },
        "PACS008CreditTransfer": {
            "message_id": "MSG-45678901",
            "transaction_id": "TRN-10987654",
            "amount": 2500.00,
            "currency": "EUR",
            "debtor": "John Doe",
            "creditor": "Jane Smith",
            "remittance_information": "Invoice 12345",
            "status": "Completed"
        },
        "PACS004Return": {
            "message_id": "MSG-56789012",
            "transaction_id": "TRN-21098765",
            "amount": 5000.00,
            "currency": "GBP",
            "return_reason": "Compliance issue",
            "original_message": "<Document><FIToFIPmtRtr>...</FIToFIPmtRtr></Document>",
            "status": "Rejected"
        },
        "SWIFT_MT103": {
            "message_id": "REFERENCE12345",
            "transaction_id": "TRN-09876543",
            "amount": 2500.00,
            "currency": "EUR",
            "debtor": "JOHN DOE",
            "creditor": "JANE SMITH",
            "remittance_information": "INVOICE 12345",
            "status": "Completed"
        }
    }
    fields = {}
    for field in required_fields.get(investigation_type, []):
        value = sample_data_map.get(investigation_type, {}).get(field, "")
        fields[field] = st.text_input(f"{field}", value=value)
    reason_default = "Payment investigation"
    fields["reason"] = st.text_input("Reason for investigation", value=reason_default)

    # Show full XML sample for selected type
    st.subheader("Full XML Sample Message")
    st.code(real_samples.get(investigation_type, ""), language="xml")

    # Auto-generate XML based on test data
    def dict_to_xml(tag, d):
        xml = f"<{tag}>\n"
        for k, v in d.items():
            xml += f"  <{k}>{v}</{k}>\n"
        xml += f"</{tag}>"
        return xml

    xml_incoming_default = dict_to_xml("Incoming", fields)
    xml_outgoing_default = dict_to_xml("Outgoing", fields)
    xml_incoming = st.text_area("Incoming XML Data", value=xml_incoming_default, height=150)
    xml_outgoing = st.text_area("Outgoing XML Data", value=xml_outgoing_default, height=150)

    if st.button("Submit Investigation"):
        manager = InquiryManager()
        inquiry = manager.create_inquiry(investigation_type, fields, fields["reason"])
        inquiry.process()
        st.subheader("Investigation Outcome")
        st.write(f"Status: {inquiry.status}")
        st.write(f"Enriched Data: {inquiry.enriched}")
        st.write(f"Suggested Action: {inquiry.action}")
        st.write(f"Closed: {inquiry.closed}")
        st.subheader("XML Data")
        st.code(xml_incoming, language="xml")
        st.code(xml_outgoing, language="xml")

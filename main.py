import streamlit as st
import requests

st.title("Amazon Seller Lookup 🛒")

seller_id = st.text_input("הכנס Seller ID:", value="AD97MR4NOW5CD")
domain_code = st.selectbox("בחר דומיין:", ["com", "co.uk", "de", "fr"])

if st.button("חפש מוכר"):
    url = "https://axesso-axesso-amazon-data-service-v1.p.rapidapi.com/amz/amazon-lookup-seller"
    querystring = {"sellerId": seller_id, "domainCode": domain_code}

    headers = {
        "x-rapidapi-key": "731515ccd3msh4ddfbac512f2f0ap10206ajsn1999eda16b11",
        "x-rapidapi-host": "axesso-axesso-amazon-data-service-v1.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    with st.spinner("שולף נתונים מאמזון..."):
        response = requests.get(url, headers=headers, params=querystring)
        if response.status_code == 200:
            st.success("הנתונים נשלפו בהצלחה!")
            st.json(response.json())
        else:
            st.error(f"שגיאה: {response.status_code}")
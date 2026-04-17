import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sertifikat platforma", layout="wide")

st.title("🌐 Sertifikat va logistika platformasi")

# TAB lar
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🌍 Sertifikat saytlar",
    "📑 Sertifikat turlari",
    "🇪🇺 Yevropa qonunchiligi",
    "🚚 Logistika",
    "🏷 Brendlar",
    "📦 GTD tekshirish"
])

# ===================== 1-TAB =====================
with tab1:
    st.header("🌍 Sertifikat verifikatsiya saytlar")

    data = [
        ["OAE (Dubay)", "https://www.dubaichamber.ae/verify"],
        ["OAE (Dubay)", "http://dcwebapps.dubaichamber.com:8080/onlineverify/verificationEN.htm"],
        ["OAE (Dubay)", "http://www.dubaichamber.com/eservices/document-verification"],

        ["Rossiya", "https://www.verification.tpprf.ru"],

        ["Janubiy Koreya", "https://www.korcham.net"],
        ["Janubiy Koreya", "https://www.customs.go.kr/koshome/co/CertificateOfOriginView.do"],
        ["Janubiy Koreya", "https://cert.korcham.net/search"],

        ["Buyuk Britaniya", "https://www.certifcateoforigin.com"],
        ["Buyuk Britaniya", "https://www.ecert.sgs.com/"],

        ["Germaniya", "https://cert.ihk.de"],
        ["Belgiya", "https://www.digichambers.be/verify"],
        ["Belarus", "https://certs.cci.by"],

        ["Xalqaro savdo palatasi", "http://certificates.iccwbo.org/"],

        ["Singapur", "https://www.certoforign.com"],

        ["Xitoy", "https://www.co-ccpit.org"],
        ["Xitoy", "https://www.ccpit-eco.org"],

        ["Shveytsariya", "https://www.e-verify.ch/e-verify/"],

        ["Gruziya", "http://www.rs.ge/Default.aspx?sec_id=6277&lang=2"],

        ["Indoneziya", "http://kadin-indonesia.or.id/"],

        ["AQSH / Argentina / Kanada", "https://www.certificateoforigin.com"],

        ["Ispaniya", "http://exportdocs.camara.es/verification"],

        ["Eron", "https://cscs.chambertrust.ir/login.do"],

        ["Polsha", "https://www.czg.pl"],

        ["MDH", "https://www.cisminsk.by/"],

        ["Italiya", "https://co.camcom.infocamere.it"],

        ["Bangladesh", "http://www.mccibd.org/"],

        ["Avstriya", "http://pruefung.signatur.rtr.at"],

        ["Bolgariya", "http://www.isco.bg"],

        ["Braziliya", "http://www.acs.org.br"],

        ["Buyuk Britaniya (Bristol)", "http://www.e-zcert.com"],

        ["Yaponiya", "http://ref.jeei.or.jp"],

        ["Saudiya Arabistoni", "https://v.mci.gov.sa/Verification/PageVerify.aspx?lang=en"],

        ["Hindiston", "https://fieo.upliftindia.com/coc/fieologin.aspx"],

        ["Ukraina (umumiy)", "https://verify.ucci.org.ua/ru"],
        ["Ukraina (ST-1)", "https://ucci-service.org/ru/verify"],
    ]

    df = pd.DataFrame(data, columns=["Davlat", "Sertifikat sayti"])

    # Qidiruv
    search = st.text_input("🔍 Qidirish")
    if search:
        df = df[df["Davlat"].str.contains(search, case=False)]

    # Clickable link
    df["Sertifikat sayti"] = df["Sertifikat sayti"].apply(
        lambda x: f'<a href="{x}" target="_blank">🔗 Ochish</a>'
    )

    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


# ===================== 2-TAB =====================
with tab2:
    st.header("📑 Sertifikat turlari")

    df = pd.DataFrame([
        ["EUR.1", "Preferensial sertifikat", "https://www.ups.com/intl_forms/formslibrary"],
        ["Form A", "GSP tizimi", "https://www.ups.com/intl_forms/formslibrary"],
        ["CO", "Oddiy sertifikat", "https://www.ups.com/intl_forms/formslibrary"],
    ], columns=["Turi", "Tavsif", "Manba"])

    df["Manba"] = df["Manba"].apply(lambda x: f'<a href="{x}" target="_blank">📄 Ko‘rish</a>')
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


# ===================== 3-TAB =====================
with tab3:
    st.header("🇪🇺 Yevropa qonunchiligi")

    df = pd.DataFrame([
        ["EU Regulation 2454/93", "https://eur-lex.europa.eu/legal-content/en/ALL/?uri=CELEX:31993R2454"]
    ], columns=["Qonun", "Havola"])

    df["Havola"] = df["Havola"].apply(lambda x: f'<a href="{x}" target="_blank">📖 Ochish</a>')
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


# ===================== 4-TAB =====================
with tab4:
    st.header("🚚 Logistika")

    df = pd.DataFrame([
        ["DHL hisoblash", "https://www.dhlexpress.nl/en/calculate-rates-and-transit-times#destination"]
    ], columns=["Xizmat", "Link"])

    df["Link"] = df["Link"].apply(lambda x: f'<a href="{x}" target="_blank">🚀 Ochish</a>')
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


# ===================== 5-TAB =====================
with tab5:
    st.header("🏷 Brendlar")

    df = pd.DataFrame([
        ["Brendlar mamlakat bo‘yicha", "https://www.next-brands.com/c/brand/country"]
    ], columns=["Tavsif", "Link"])

    df["Link"] = df["Link"].apply(lambda x: f'<a href="{x}" target="_blank">🔎 Ochish</a>')
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


# ===================== 6-TAB =====================
with tab6:
    st.header("📦 GTD tekshirish")

    df = pd.DataFrame([
        ["EU MRN tekshirish", "http://ec.europa.eu/taxation_customs/dds2/ecs/ecs_home.jsp"]
    ], columns=["Xizmat", "Link"])

    df["Link"] = df["Link"].apply(lambda x: f'<a href="{x}" target="_blank">📦 Tekshirish</a>')
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)
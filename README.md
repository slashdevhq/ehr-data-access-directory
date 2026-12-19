<a href="https://slashdev.io/healthcare/ehr-integration-ecw-athenahealth-nextgen"><img src="assets/banner.jpg" alt="Does your EHR have an API? Public data access routes for 13 EHR and dental systems: APIs, exports, reports and fees, with official sources. By Slashdev" width="100%"></a>

# EHR API directory: how to get data out of 13 EHR and dental systems

**Most of the big EHR and dental systems have an API, but the API that is free is often not the one with your appointments and billing.** This directory shows what each vendor documents in public, who approves access, what it costs where a price is published, and which route to try first.

It covers eClinicalWorks, athenahealth, ModMed, NextGen, Tebra, AdvancedMD, Epic, Oracle Health, DrChrono and Elation, plus the dental systems Dentrix, Open Dental and Eaglesoft.

**Last checked: December 19, 2026.** Slashdev is an independent company. We are not affiliated with, sponsored by or endorsed by any vendor listed here. The order is not a ranking.

**On this page:** [Quick answers](#quick-answers) · [Pick a route](#pick-a-route-by-what-you-need) · [What FHIR gives you](#what-fhir-usually-gives-you-and-what-it-doesnt) · [The export rule](#the-export-your-ehr-has-to-offer) · [EHR systems](#ehr-systems) · [Dental systems](#dental-systems) · [Email to send](#an-email-to-send-any-vendor) · [Questions](#common-questions) · [Use the data](#use-the-data) · [How we check](#how-we-check)

---

## Quick answers

| Mark | What it means |
|---|---|
| 🟢&nbsp;Documented | The vendor describes it on a public page we opened |
| 🟡&nbsp;Limited | It exists, but only for some products or cases, it leaves out key records, or key details aren't public |
| ⚪&nbsp;Not&nbsp;found | We looked and found nothing public. **This is not a no** |
| ➖&nbsp;Not&nbsp;checked | We didn't get to it, or the vendor's site blocked our visit. **This is not a no either** |

### EHRs

<!-- quick:EHR -->
| System | FHIR API | Other API | Appointments | Billing | Bulk export | EHI export | Scheduled reports | Published fees |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **[eClinicalWorks](#does-eclinicalworks-have-an-api)** | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 | 🟡 | 🟢 | 🟡 |
| **[athenahealth](#does-athenahealth-have-an-api)** | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ |
| **[ModMed](#does-modmed-have-an-api)** | 🟢 | 🟢 | 🟢 | 🟡 | 🟡 | 🟢 | 🟢 | 🟡 |
| **[NextGen](#does-nextgen-have-an-api)** | 🟢 | 🟢 | 🟡 | 🟡 | 🟡 | ➖ | ➖ | 🟢 |
| **[Tebra (formerly Kareo)](#does-tebra-have-an-api)** | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 | 🟢 | 🟡 | 🟡 |
| **[AdvancedMD](#does-advancedmd-have-an-api)** | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 |
| **[Epic](#does-epic-have-an-api)** | 🟢 | 🟢 | ➖ | ➖ | 🟡 | 🟢 | ➖ | 🟡 |
| **[Oracle Health (formerly Cerner)](#does-oracle-health-have-an-api)** | 🟢 | ➖ | ➖ | ➖ | 🟡 | ➖ | ➖ | ➖ |
| **[DrChrono](#does-drchrono-have-an-api)** | 🟡 | 🟢 | 🟢 | 🟢 | ➖ | ➖ | ➖ | ➖ |
| **[Elation Health](#does-elation-have-an-api)** | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 | ➖ | 🟡 |
<!-- /quick:EHR -->

### Dental

<!-- quick:Dental -->
| System | FHIR API | Other API | Appointments | Billing | Bulk export | EHI export | Scheduled reports | Published fees |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **[Dentrix](#does-dentrix-have-an-api)** | ⚪ | 🟢 | 🟢 | 🟢 | 🟡 | ➖ | 🟢 | 🟡 |
| **[Open Dental](#does-open-dental-have-an-api)** | 🟡 | 🟢 | 🟢 | 🟢 | 🟢 | ⚪ | 🟡 | 🟢 |
| **[Eaglesoft](#does-eaglesoft-have-an-api)** | ⚪ | 🟡 | ⚪ | ⚪ | ⚪ | ➖ | ➖ | ⚪ |
<!-- /quick:Dental -->

**Bulk export** means many records at once. **EHI export** means the copy of all electronic health information that [certified EHRs have to offer](#the-export-your-ehr-has-to-offer). Click a system for details and sources.

---

## Pick a route by what you need

<img src="assets/pick-a-route.jpg" alt="Start from the job, not the API. Dashboard: scheduled reports or a reporting database. Live updates: the vendor's own API. Patient app: FHIR. Full copy: EHI export" width="100%">

| You want to | Try first | Where we found it documented |
|---|---|---|
| **Build a dashboard of visits and collections** | Scheduled reports, or a reporting database | eClinicalWorks eBO, AdvancedMD ODBC, Elation Hosted Database, Open Dental queries, ModMed AI Analytics |
| **Read appointments and billing from code** | The vendor's own API, not FHIR | Tebra, Open Dental, Dentrix and DrChrono for both. ModMed for appointments and charges |
| **Build an app patients connect to** | FHIR | eClinicalWorks, ModMed, NextGen, Tebra, AdvancedMD, Epic, Oracle Health, Elation |
| **Analyze clinical data for many patients** | FHIR bulk export | ModMed, NextGen Office, Tebra, Oracle Health |
| **Keep a full copy, or change systems** | EHI export | eClinicalWorks, ModMed, Tebra, AdvancedMD, Epic. Not Elation on its own, because its export has no appointment history. Tebra's page doesn't mention appointments, and eClinicalWorks' format page didn't open for us, so ask both first |
| **Avoid building anything** | A vendor the EHR company already approved | Dentrix and Eaglesoft both point practices to approved vendors |

**You often need two routes:** one export to load the history, then a report or API to keep it current.

**Avoid screen scraping.** Tools that log in as a staff member and copy the screen can break with any update. They can also break your contract: [Eaglesoft's 2023 license](https://pattersonsupport.custhelp.com/euf/assets/Answers/33604/EagleSoft%20EULA%20Final-Final%2010-11-23.pdf) bans it.

---

## What FHIR usually gives you, and what it doesn't

**FHIR is the standard way for software to read health records. It is good for clinical data and usually weak for business reports.** "We have a FHIR API" is a true answer that may not help you.

<img src="assets/fhir-or-not.jpg" alt="What certified FHIR APIs usually cover: patients, conditions, medications, lab results, visits and insurance. What to ask about separately: appointment status, no-shows, charges, payments and denials" width="100%">

What the vendors' own pages show:

- **ModMed:** the certified bulk export lists [25 types of record](https://portal.api.modmed.com/reference/post_export), including patients, conditions and insurance. Appointments and charges aren't on the list. Both are in its separate, paid API.
- **Tebra:** the [FHIR guide](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf) lists clinical records and basic visit details. Appointments, charges and payments are in its [SOAP API](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration).
- **AdvancedMD:** its FHIR API is [read only](https://www.advancedmd.com/group-practice/developer-solutions/). To add or change data, you need the Connect APIs.
- **Elation:** its FHIR API is also [read and search only](https://help.elationhealth.com/core-developer-faq).

**There are exceptions.** Open Dental's [FHIR specification](https://www.opendental.com/resources/OpenDentalFHIR19-4Spec.pdf) for version 19.4 does include appointments. Ask for the list of data before you plan around it.

---

## The export your EHR has to offer

**Certified EHRs that store electronic health information must be able to export it, for one patient or for the whole practice.** The rule is [45 CFR 170.315(b)(10)](https://www.ecfr.gov/current/title-45/section-170.315).

- **One patient:** a user you've authorized can create the export at any time, without help from the vendor.
- **The whole practice:** the vendor may need to help. The rule sets no deadline in days, so ask for a date in writing.
- **Format:** "electronic and in a computable format", with a public link that explains it. The vendor picks the format, so two EHRs can send you very different files.

**"Export" doesn't always mean everything.** Elation says its export [has no appointment history](https://help.elationhealth.com/articles/EHI-Export-Criteria). AdvancedMD splits its data [across several exports](https://www.advancedmd.com/medical-office-software/data-export/). Before you cancel a system, ask in writing about appointments, billing, notes and images, then open the files and check.

**It's good for** loading history, keeping your own copy or changing systems. **It's a poor fit for** a daily dashboard, because it's a full copy each time.

**Does it apply to your system?** Only if the product is certified for this. Look it up in the government's [Certified Health IT Product List](https://chpl.healthit.gov). We didn't check the dental systems against that list.

**Your rights, in short.** Federal [information blocking rules](https://www.ecfr.gov/current/title-45/part-171) limit how EHR vendors can get in the way of access to electronic health information. Vendors can charge some fees. But the [fee exception](https://www.ecfr.gov/current/title-45/section-171.302) doesn't protect a fee for using the certified export to switch EHRs, or a fee to export or convert data that wasn't agreed in writing when you bought the system. If you think a fee breaks the rules, ask a healthcare lawyer.

---

# The directory

## EHR systems

<!-- system:eclinicalworks -->
### Does eClinicalWorks have an API?

**Yes.** eClinicalWorks has FHIR APIs for patient apps, provider apps and bulk access, plus a separate healow Scheduling API for booking. For dashboards, its scheduled eBO reports are usually the quicker route.

**For reports, look first at:** eBO scheduled reports.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4 for patient apps, provider apps and bulk access | [1](https://www.eclinicalworks.com/resources/certified-ehr-technology/) |
| **Other API** | 🟢&nbsp;Documented | healow Scheduling API for booking, and HL7 messages | [1](https://connect4.healow.com/apps/jsp/dev/r4/gettingStarted.jsp), [2](https://www.eclinicalworks.com/products-services/interoperability/practice-management-integrations/) |
| **Appointments** | 🟢&nbsp;Documented | In eBO reports and HL7 SIU messages. The healow API is for booking, not reporting | [1](https://www.eclinicalworks.com/products-services/ebo/), [2](https://www.eclinicalworks.com/products-services/interoperability/practice-management-integrations/) |
| **Billing** | 🟢&nbsp;Documented | In eBO reports, HL7 DFT messages and outbound 837 claim files | [1](https://www.eclinicalworks.com/products-services/ebo/), [2](https://www.eclinicalworks.com/products-services/interoperability/financial-integrations/) |
| **Bulk export** | 🟡&nbsp;Limited | There is a bulk FHIR API, but its portal returned an error, so we couldn't confirm what it covers | [1](https://www.eclinicalworks.com/resources/certified-ehr-technology/) |
| **EHI export** | 🟡&nbsp;Limited | One patient on demand, the whole practice by request. The page that explains the format returned an error | [1](https://www.eclinicalworks.com/resources/certified-ehr-technology/) |
| **Scheduled reports** | 🟢&nbsp;Documented | All eBO reports can be scheduled and sent by email | [1](https://www.eclinicalworks.com/products-services/ebo/) |
| **How you get access** | 🟢&nbsp;Documented | The practice turns FHIR on inside eClinicalWorks (On-Demand Activation) | [1](https://www.eclinicalworks.com/resources/certified-ehr-technology/) |
| **Published fees** | 🟡&nbsp;Limited | Certified FHIR APIs are free for now, with 30 days' notice of any fee. The Scheduling API needs a pricing agreement, and we found no amounts | [1](https://www.eclinicalworks.com/resources/certified-ehr-technology/), [2](https://connect4.healow.com/apps/jsp/dev/devHome.jsp) |
| **Developer pages** | 🟢&nbsp;Documented | Patient app documentation is public, and there is a sandbox | [1](https://connect4.healow.com/apps/jsp/dev/r4/gettingStarted.jsp) |

> "at no cost at this time" ([source](https://www.eclinicalworks.com/resources/certified-ehr-technology/))

**Want help with it?** See [eClinicalWorks data access](https://slashdev.io/eclinicalworks-data-access).
<!-- /system:eclinicalworks -->

---

<!-- system:athenahealth -->
### Does athenahealth have an API?

**We couldn't confirm the details ourselves.** athenahealth runs public developer and certification pages, but its sites refused our automated visits, and we don't work around blocks. So every row below is "not checked", which says nothing about what athenahealth offers. Open the links below to see its current answer.

**Look here yourself:** [Developer portal](https://www.athenahealth.com/developer-portal), [API documentation](https://docs.athenahealth.com/api/), [EHI export guide on its FHIR documentation site](https://docs.mydata.athenahealth.com/fhir-r4/ehiexport.html).

**Want help with it?** See [athenahealth data access](https://slashdev.io/athenahealth-data-access).
<!-- /system:athenahealth -->

---

<!-- system:modmed -->
### Does ModMed have an API?

**Yes, two.** ModMed has a certified FHIR API with no fee, and a paid Proprietary API that adds appointments and charges. The paid one works with EMA and ModMed Practice Management. It doesn't support gGastro.

**For reports, look first at:** Proprietary API for appointments and charges, or ModMed AI Analytics for scheduled reports.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4 for EMA, ModMed Practice Management, ModMed GI and gGastro | [1](https://portal.api.modmed.com/) |
| **Other API** | 🟢&nbsp;Documented | EMA Proprietary API: create, read, search and update | [1](https://portal.api.modmed.com/), [2](https://portal.api.modmed.com/docs/ema-proprietary-api) |
| **Appointments** | 🟢&nbsp;Documented | In the Proprietary API. They aren't on the certified bulk export's list | [1](https://portal.api.modmed.com/reference/get_fhir-v2-appointment), [2](https://portal.api.modmed.com/reference/post_export) |
| **Billing** | 🟡&nbsp;Limited | Charges are in the Proprietary API. We found no payments or claims in its public list | [1](https://portal.api.modmed.com/reference/chargesfinancial) |
| **Bulk export** | 🟡&nbsp;Limited | The certified API exports 25 types of record for all patients. The list has no appointments, charges or payments. Document records are on it | [1](https://portal.api.modmed.com/reference/post_export) |
| **EHI export** | 🟢&nbsp;Documented | One patient from inside EMA. All patients through a support case. CSV files, with visits as PDFs and other files in the format they were stored in. These pages don't say what's left out, so ask about appointments and billing. Custom exports may cost extra | [1](https://www.modmed.com/onc-certification/), [2](https://www.modmed.com/wp-content/uploads/2025/02/crp-12146-EMA-Mandatory-Disclosures-Feb-25-Update-FINAL.pdf) |
| **Scheduled reports** | 🟢&nbsp;Documented | ModMed AI Analytics can send scheduled PDF or Excel reports to people you choose | [1](https://www.modmed.com/press-release/modmed-launches-new-modmed-ai-analytics-at-momentum-2026/) |
| **How you get access** | 🟢&nbsp;Documented | Certified: register the app, then a practice admin adds its client ID for bulk access. Proprietary: request developer tools | [1](https://portal.api.modmed.com/docs/register-to-become-a-modmed-certified-fhir-api-vendor), [2](https://portal.api.modmed.com/docs/ema-proprietary-api) |
| **Published fees** | 🟡&nbsp;Limited | No fee for the certified API or the standard EHI export. The Proprietary API has a fee, but we found no amount | [1](https://www.modmed.com/wp-content/uploads/2025/02/crp-12146-EMA-Mandatory-Disclosures-Feb-25-Update-FINAL.pdf) |
| **Developer pages** | 🟢&nbsp;Documented | Public documentation for both APIs | [1](https://portal.api.modmed.com/) |

> "It will not be able to support gGastro customers." ([source](https://portal.api.modmed.com/))

**Want help with it?** See [ModMed data access](https://slashdev.io/modmed-data-access).
<!-- /system:modmed -->

---

<!-- system:nextgen -->
### Does NextGen have an API?

**Yes.** NextGen Enterprise has Enterprise APIs with more than 800 routes, plus FHIR. NextGen Office has FHIR APIs, including a bulk one with published prices. Check which product you have first, because the answers differ.

**For reports, look first at:** Open Access Developer Program on Enterprise, which has no fee for a client's own apps.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | Enterprise: DSTU2 and R4 for patient apps. Office: R4 | [1](https://www.nextgen.com/api) |
| **Other API** | 🟢&nbsp;Documented | Enterprise only: a REST API with more than 800 routes, some of which can write data | [1](https://www.nextgen.com/api) |
| **Appointments** | 🟡&nbsp;Limited | NextGen says its Enterprise APIs cover practice management data. Its public documentation covers USCDI data, the federal core set of mostly clinical records, and we found no appointments in it. You get the full documentation after sending NextGen your developer details | [1](https://www.nextgen.com/api), [2](https://www.nextgen.com/api/enterprise-uscdi-documentation) |
| **Billing** | 🟡&nbsp;Limited | Same as appointments. The public documentation has a few billing codes, but we found no charge or payment records in it | [1](https://www.nextgen.com/api), [2](https://www.nextgen.com/api/enterprise-uscdi-documentation) |
| **Bulk export** | 🟡&nbsp;Limited | Office has a Bulk FHIR API for USCDI data, the federal core set of mostly clinical records. The limit is one request per patient per week. We found no bulk API described for Enterprise | [1](https://www.nextgen.com/api), [2](https://www.nextgen.com/api/regulatory-ngo) |
| **How you get access** | 🟢&nbsp;Documented | Enterprise: submit the onboarding form, sign API terms and test before going live. Office: contact the API team | [1](https://www.nextgen.com/api), [2](https://www.nextgen.com/api/regulatory-nge), [3](https://www.nextgen.com/api/regulatory-ngo) |
| **Published fees** | 🟢&nbsp;Documented | Office, per vendor per practice: Smart App Launch is $2,400 once plus $50 a month, and bulk FHIR is $2,400 once plus $100 a month. Enterprise: free for patient apps and for a client's own apps, variable for vendors | [1](https://www.nextgen.com/api/regulatory-ngo), [2](https://www.nextgen.com/api/regulatory-nge), [3](https://www.nextgen.com/developer-program) |
| **Developer pages** | 🟢&nbsp;Documented | Public Enterprise API documentation for USCDI data, and public FHIR documentation. Full Enterprise documentation comes after you send your developer details | [1](https://www.nextgen.com/api), [2](https://www.nextgen.com/api/enterprise-uscdi-documentation) |

**Not checked:** EHI export (A help page for exporting a patient's EHI exists, but its text didn't load for us); Scheduled reports (The report help pages didn't load for us).

> "NextGen Office Bulk FHIR API - $2,400" ([source](https://www.nextgen.com/api/regulatory-ngo))

**Look here yourself:** [NextGen Enterprise help page on extracting patient EHI, which didn't load for us](https://docs.nextgen.com/en-US/file-maintenance-help-for-nextgenc2ae-enterprise-3270135/extract-patient-ehi-290684).

**Want help with it?** See [NextGen data access](https://slashdev.io/nextgen-data-access).
<!-- /system:nextgen -->

---

<!-- system:tebra -->
### Does Tebra have an API?

**Yes.** Tebra's SOAP API covers appointments, charges and payments, and a separate FHIR API covers clinical records. Tebra doesn't push updates out, so your system has to ask for new data.

**For reports, look first at:** SOAP API.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | Clinical records for patient, clinician and backend apps | [1](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf) |
| **Other API** | 🟢&nbsp;Documented | SOAP API. Tebra says it has no HL7 messaging, and doesn't push data out | [1](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration) |
| **Appointments** | 🟢&nbsp;Documented | Read, create and delete through the SOAP API | [1](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration) |
| **Billing** | 🟢&nbsp;Documented | Read charges, payments and transactions through the SOAP API | [1](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration) |
| **Bulk export** | 🟡&nbsp;Limited | Clinical data only. The built-in export gives a summary of care file and documents for patients seen by the providers and in the dates you pick. The page doesn't mention appointments or billing. Backend FHIR apps can also make approved bulk transfers | [1](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf), [2](https://helpme.tebra.com/Platform/Practice_Settings/Data_Management/Export_Patient_Clinical_Data) |
| **EHI export** | 🟢&nbsp;Documented | One patient or all of them, with no developer help. Clinical records as C-CDA files, claims and billing as PDFs, and uploaded documents in their original format. The page doesn't mention appointments | [1](https://www.tebra.com/tebra-resources/macra-mips) |
| **Scheduled reports** | 🟡&nbsp;Limited | Clinical exports can repeat weekly or monthly. We found no scheduled appointment or billing reports | [1](https://helpme.tebra.com/Platform/Practice_Settings/Data_Management/Export_Patient_Clinical_Data) |
| **How you get access** | 🟢&nbsp;Documented | SOAP: your system administrator creates a customer key. FHIR backend apps: Customer Care turns it on for the practice | [1](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration), [2](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf) |
| **Published fees** | 🟡&nbsp;Limited | No fee for patient FHIR apps. Clinician and bulk apps cost extra, but we found no amounts, or any fee stated for SOAP | [1](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf) |
| **Developer pages** | 🟢&nbsp;Documented | Public SOAP help pages, and a portal called appSphere for FHIR apps | [1](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration), [2](https://www.tebra.com/wp-content/uploads/2025/05/Tebra-FHIR-API-User-Guide.pdf) |

> "Tebra’s API is a SOAP-based web service." ([source](https://helpme.tebra.com/Tebra_PM/12_API_and_Integration))

**Want help with it?** See [Tebra data access](https://slashdev.io/tebra-data-access).
<!-- /system:tebra -->

---

<!-- system:advancedmd -->
### Does AdvancedMD have an API?

**Yes, and it has a reporting route too.** AdvancedMD has its own Connect APIs, read-only FHIR APIs, and an ODBC driver. ODBC is a standard way to run database queries, and AdvancedMD suggests it for data warehouses.

**For reports, look first at:** ODBC, or Data Export if you only need a one-time copy.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4, read only, for patient and provider apps | [1](https://www.advancedmd.com/group-practice/developer-solutions/) |
| **Other API** | 🟢&nbsp;Documented | Connect APIs in XML-RPC and REST formats, plus ODBC | [1](https://www.advancedmd.com/group-practice/developer-solutions/) |
| **Appointments** | 🟢&nbsp;Documented | Connect APIs list appointment scheduling as a use. The Data Export can include appointments | [1](https://www.advancedmd.com/group-practice/developer-solutions/), [2](https://www.advancedmd.com/medical-office-software/data-export/) |
| **Billing** | 🟢&nbsp;Documented | The Data Export includes charges, payments and write-offs | [1](https://www.advancedmd.com/medical-office-software/data-export/) |
| **Bulk export** | 🟢&nbsp;Documented | ODBC for a full copy and then changes only. Or a Data Export as a Microsoft Access file, with patient details, appointments, charges and payments. Clinical records and scanned images are separate exports | [1](https://www.advancedmd.com/group-practice/developer-solutions/), [2](https://www.advancedmd.com/medical-office-software/data-export/) |
| **EHI export** | 🟢&nbsp;Documented | No single file has everything. For one patient, you run separate reports for billing, visits and the chart. For all patients, there are three exports: practice management, clinical data, and scanned documents and images. The last two need AdvancedMD's help | [1](https://www.advancedmd.com/medical-office-software/data-export/) |
| **Scheduled reports** | 🟢&nbsp;Documented | The standard Report Center can run key reports on a schedule | [1](https://www.advancedmd.com/learn/practice-management-demo/) |
| **How you get access** | 🟢&nbsp;Documented | Sign a developer agreement, build in the sandbox, then show the integration working to get live access | [1](https://www.advancedmd.com/group-practice/developer-solutions/) |
| **Published fees** | 🟡&nbsp;Limited | No fee for FHIR, or for EHI export of one patient or when changing EHR. Other exports may cost extra. Connect API fees apply, but we found no amounts | [1](https://info.advancedmd.com/rs/332-PCG-555/images/advancedmd-sheet-costsLimitationDisclosure.pdf), [2](https://www.advancedmd.com/group-practice/developer-solutions/) |
| **Developer pages** | 🟡&nbsp;Limited | Public overview. Full documentation comes after you sign, and the older developer address sent us to a status page | [1](https://www.advancedmd.com/group-practice/developer-solutions/) |

> "Developers can use SQL queries via ODBC to extract client data directly from AdvancedMD systems." ([source](https://www.advancedmd.com/group-practice/developer-solutions/))

**Want help with it?** See [AdvancedMD data access](https://slashdev.io/advancedmd-data-access).
<!-- /system:advancedmd -->

---

<!-- system:epic -->
### Does Epic have an API?

**Yes.** Epic publishes its API and interface specifications on open.epic and says more than 750 of them have no cost. If you work with a hospital or clinic on Epic, bring in its IT team early.

**For reports, look first at:** open.epic, with the health system's IT team.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4, including USCDI v5 data from the August 2026 release | [1](https://open.epic.com/) |
| **Other API** | 🟢&nbsp;Documented | Web services and standard interfaces as well as FHIR | [1](https://open.epic.com/) |
| **Bulk export** | 🟡&nbsp;Limited | Epic points to FHIR bulk data access as an option. We didn't check its limits | [1](https://open.epic.com/EHITables) |
| **EHI export** | 🟢&nbsp;Documented | A manual, one-time export as tab-separated files, with a public index of the tables. Images and rich text documents may not be in the tables, but come as a separate download. What's included depends on the health system's setup | [1](https://open.epic.com/EHITables) |
| **Published fees** | 🟡&nbsp;Limited | More than 750 APIs and interfaces at no cost. We didn't check what paid programs cost | [1](https://open.epic.com/) |
| **Developer pages** | 🟢&nbsp;Documented | Public specifications, playbooks and app templates | [1](https://open.epic.com/) |

**Not checked:** Appointments; Billing; Scheduled reports; How you get access.

> "EHI Export functionality allows health systems to do a manual one-time export of health data for one or more patients." ([source](https://open.epic.com/EHITables))
<!-- /system:epic -->

---

<!-- system:oracle-health -->
### Does Oracle Health have an API?

**Yes.** Oracle documents FHIR R4 APIs for its Millennium platform in public, including bulk export for a group of patients. It no longer supports the older DSTU 2 version.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4 on the Millennium platform | [1](https://docs.oracle.com/en/industries/health/millennium-platform-apis/) |
| **Bulk export** | 🟡&nbsp;Limited | Core clinical data, for a group or a list of patients. Oracle says its Patient Export can't export all patients at once | [1](https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfbda/bulk_data_access.html) |
| **Developer pages** | 🟢&nbsp;Documented | Public documentation, with open and secure sandboxes | [1](https://docs.oracle.com/en/industries/health/millennium-platform-apis/) |

**Not checked:** Other API; Appointments; Billing; EHI export; Scheduled reports; How you get access; Published fees (Oracle has a page on API access and fees that we didn't open).

> "Oracle no longer supports DSTU 2 FHIR APIs." ([source](https://docs.oracle.com/en/industries/health/millennium-platform-apis/))
<!-- /system:oracle-health -->

---

<!-- system:drchrono -->
### Does DrChrono have an API?

**Yes.** DrChrono publishes its REST API reference, which covers appointments and billing. The default limit is 500 calls an hour.

**For reports, look first at:** REST API.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟡&nbsp;Limited | Its API terms cover FHIR APIs. We didn't check which data they return | [1](https://app.drchrono.com/api-docs/) |
| **Other API** | 🟢&nbsp;Documented | REST API with webhooks, which tell your system when something changes | [1](https://app.drchrono.com/api-docs/) |
| **Appointments** | 🟢&nbsp;Documented | An appointments endpoint is listed | [1](https://app.drchrono.com/api-docs/) |
| **Billing** | 🟢&nbsp;Documented | Transactions, billing profiles and explanations of benefits are listed | [1](https://app.drchrono.com/api-docs/) |
| **How you get access** | 🟢&nbsp;Documented | Register a developer account and accept the API terms | [1](https://app.drchrono.com/api-docs/) |
| **Developer pages** | 🟢&nbsp;Documented | Public API reference | [1](https://app.drchrono.com/api-docs/) |

**Not checked:** Bulk export; EHI export; Scheduled reports; Published fees.

> "By default, applications are limited to 500 calls per hour." ([source](https://app.drchrono.com/api-docs/))
<!-- /system:drchrono -->

---

<!-- system:elation -->
### Does Elation have an API?

**Yes, and it offers a reporting database too.** Elation's Core Developer add-on gives a practice the REST API, webhooks and a Hosted Database you can query with SQL. Elation says the Hosted Database is built for analytics.

**For reports, look first at:** Hosted Database.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟢&nbsp;Documented | FHIR R4, read and search only | [1](https://help.elationhealth.com/core-developer-faq) |
| **Other API** | 🟢&nbsp;Documented | REST API 2.0, webhooks and HL7 | [1](https://help.elationhealth.com/core-developer-faq), [2](https://help.elationhealth.com/llms.txt) |
| **Appointments** | 🟢&nbsp;Documented | There is a Scheduling API | [1](https://help.elationhealth.com/llms.txt) |
| **Billing** | 🟢&nbsp;Documented | There is a Billing API. We didn't check its fields | [1](https://help.elationhealth.com/llms.txt) |
| **Bulk export** | 🟢&nbsp;Documented | The Hosted Database, through Snowflake, updated once a day. Part of the paid Core Developer add-on. It has appointment tables, and billing data only for practices on Elation Billing. The table list is public | [1](https://help.elationhealth.com/core-developer-access), [2](https://help.elationhealth.com/core-developer), [3](https://help.elationhealth.com/core-developer-faq) |
| **EHI export** | 🟡&nbsp;Limited | Elation says appointment history isn't included. It also leaves out free text in the billing notes and in the Notes and Chart Management part of patient demographics. Confidential notes are left out by default, but a practice can choose to include them in a whole-practice export. One patient at a time by an Admin user, or the whole practice by request to Elation. Files are PDF, XML or images | [1](https://help.elationhealth.com/articles/EHI-Export-Criteria) |
| **How you get access** | 🟢&nbsp;Documented | Free sandbox first, after signing an API agreement. Live access for your own build needs Core Developer | [1](https://help.elationhealth.com/core-developer-faq), [2](https://help.elationhealth.com/core-developer-access) |
| **Published fees** | 🟡&nbsp;Limited | Charged for every provider, with no per-call charges. There is a pricing page we didn't open | [1](https://help.elationhealth.com/core-developer-faq) |
| **Developer pages** | 🟢&nbsp;Documented | Public documentation | [1](https://help.elationhealth.com/llms.txt) |

**Not checked:** Scheduled reports.

> "The Hosted Database is built for analytics, not for driving live workflows." ([source](https://help.elationhealth.com/core-developer-faq))
<!-- /system:elation -->

---

## Dental systems

<!-- system:dentrix -->
### Does Dentrix have an API?

**Yes.** Henry Schein One runs an API program for Dentrix, and a separate one for Dentrix Ascend. The rows below are about Dentrix, the version installed in your office. Its API runs inside your office too, so a cloud dashboard needs a small program installed there.

**For reports, look first at:** An already approved vendor, or the Reports and Tasks Scheduler.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | ⚪&nbsp;Not&nbsp;found | The pages we read don't mention FHIR. They do say there is no HL7 interface | None |
| **Other API** | 🟢&nbsp;Documented | Dentrix API, with ODBC access for approved apps | [1](https://ddp.dentrix.com/pages/faq) |
| **Appointments** | 🟢&nbsp;Documented | On the published list of API functions, as patient appointments | [1](https://ddp.dentrix.com/pages/faq) |
| **Billing** | 🟢&nbsp;Documented | Ledger transactions are on the published list, and there is a Claims Summary API | [1](https://ddp.dentrix.com/pages/faq) |
| **Bulk export** | 🟡&nbsp;Limited | Approved apps can query data through ODBC. We found no one-step export of everything | [1](https://ddp.dentrix.com/pages/faq) |
| **Scheduled reports** | 🟢&nbsp;Documented | The Reports and Tasks Scheduler runs reports daily, weekly, monthly or yearly | [1](https://magazine.dentrix.com/schedule-routine-tasks-and-reports-to-run-automatically/) |
| **How you get access** | 🟢&nbsp;Documented | Apply, meet the team, sign the API agreement, then get a key | [1](https://ddp.dentrix.com/pages/faq) |
| **Published fees** | 🟡&nbsp;Limited | $5,000 to set up read access and $5,000 for write access, plus a monthly royalty. The monthly amount isn't published | [1](https://ddp.dentrix.com/pages/faq) |
| **Developer pages** | 🟢&nbsp;Documented | Public FAQ with a list of API functions. Full documentation is for members | [1](https://ddp.dentrix.com/pages/faq) |

**Not checked:** EHI export.

> "$5,000 READ, $5,000 WRITE" ([source](https://ddp.dentrix.com/pages/faq))

**Look here yourself:** [Henry Schein One API Exchange, for vendors](https://www.henryscheinone.com/dental-solutions/api-exchange/api-exchange-vendors/), [Who pays for the API (customer FAQ)](https://www.henryscheinone.com/dental-solutions/api-exchange/customer-faqs/).

**Want help with it?** See [Dentrix data access](https://slashdev.io/dentrix-data-access).
<!-- /system:dentrix -->

---

<!-- system:open-dental -->
### Does Open Dental have an API?

**Yes.** Open Dental publishes its full REST API and its prices, with a free tier for reading data. It can also run a read-only SQL query and send the result as a CSV file.

**For reports, look first at:** API queries to CSV.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | 🟡&nbsp;Limited | A separate FHIR API exists. The newest specification we found is for version 19.4, so ask what is current | [1](https://www.opendental.com/site/apispecification.html), [2](https://www.opendental.com/resources/OpenDentalFHIR19-4Spec.pdf) |
| **Other API** | 🟢&nbsp;Documented | REST API that can read, create, update and delete | [1](https://www.opendental.com/site/apispecification.html) |
| **Appointments** | 🟢&nbsp;Documented | Read, create and update, including status and open slots | [1](https://www.opendental.com/site/apiappointments.html) |
| **Billing** | 🟢&nbsp;Documented | Claims, payments, payment splits and adjustments | [1](https://www.opendental.com/site/apispecification.html) |
| **Bulk export** | 🟢&nbsp;Documented | Read-only SQL queries, with results saved as CSV to your secure (SFTP) folder | [1](https://www.opendental.com/site/apiqueries.html) |
| **EHI export** | ⚪&nbsp;Not&nbsp;found | We searched its site and found nothing public | None |
| **Scheduled reports** | 🟡&nbsp;Limited | We found no built-in scheduler. A developer can run API queries on a timer | [1](https://www.opendental.com/site/apiqueries.html) |
| **How you get access** | 🟢&nbsp;Documented | Ask Open Dental for developer access (one to three business days). The office then adds and controls the key | [1](https://www.opendental.com/site/apisetup.html) |
| **Published fees** | 🟢&nbsp;Documented | Per location, per month, paid by the developer: free to read, $15 with queries, $30 or $35 for more | [1](https://www.opendental.com/site/apipermissions.html) |
| **Developer pages** | 🟢&nbsp;Documented | Full public documentation | [1](https://www.opendental.com/site/apispecification.html) |

> "Free - Read All (1 request per 5 seconds throttle)" ([source](https://www.opendental.com/site/apipermissions.html))

**Want help with it?** See [Open Dental data access](https://slashdev.io/open-dental-data-access).
<!-- /system:open-dental -->

---

<!-- system:eaglesoft -->
### Does Eaglesoft have an API?

**Yes, but very little about it is public.** Patterson's support site says the Eaglesoft API installs with the Eaglesoft server. Patterson tells practices to use only vendors it has authorized, and we found no public list of the data the API covers.

**For reports, look first at:** A vendor on Patterson's authorized list.

| What | Public? | What we found | Source |
|---|---|---|---|
| **FHIR API** | ⚪&nbsp;Not&nbsp;found | We found nothing public | None |
| **Other API** | 🟡&nbsp;Limited | The Eaglesoft API exists for version 18 and above. We found no public documentation of what it covers | [1](https://pattersonsupport.custhelp.com/app/answers/detail/a_id/23926/~/download-and-install-eaglesoft-api) |
| **Appointments** | ⚪&nbsp;Not&nbsp;found | We found nothing public on what the API returns | None |
| **Billing** | ⚪&nbsp;Not&nbsp;found | We found nothing public on what the API returns | None |
| **Bulk export** | ⚪&nbsp;Not&nbsp;found | We found nothing public | None |
| **How you get access** | 🟢&nbsp;Documented | Use a vendor Patterson has authorized. The practice then switches that app on. The 2023 license bars scraping, and bars unapproved vendors without Patterson's written consent | [1](https://pattersonsupport.custhelp.com/app/answers/detail/a_id/18100/~/eaglesoft-third-party-integrations), [2](https://pattersonsupport.custhelp.com/app/answers/detail/a_id/23926/~/download-and-install-eaglesoft-api), [3](https://pattersonsupport.custhelp.com/euf/assets/Answers/33604/EagleSoft%20EULA%20Final-Final%2010-11-23.pdf) |
| **Published fees** | ⚪&nbsp;Not&nbsp;found | We found nothing public | None |

**Not checked:** EHI export; Scheduled reports; Developer pages (Patterson's vendor program page blocked our visit).

> "We strongly encourage you to only use services from the below authorized vendors." ([source](https://pattersonsupport.custhelp.com/app/answers/detail/a_id/18100/~/eaglesoft-third-party-integrations))

**Look here yourself:** [Patterson Innovation Connection, for software vendors](https://www.pattersondental.com/cp/software/dental-practice-management-software/patterson-innovation-connection-software-vendors).

**Want help with it?** See [Eaglesoft data access](https://slashdev.io/eaglesoft-data-access).
<!-- /system:eaglesoft -->

---

## Where official pages disagree

- **Dentrix, for practices building their own tool.** The [developer FAQ](https://ddp.dentrix.com/pages/faq) says non-commercial API accounts "aren't allowed in the program". The same page says non-commercial memberships are billed every year, and Henry Schein One's [customer FAQ](https://www.henryscheinone.com/dental-solutions/api-exchange/customer-faqs/) says practices creating custom solutions pay for API access. If you want to build for your own office, ask which one applies.
- **AdvancedMD, for exporting all patients.** The [export page](https://www.advancedmd.com/medical-office-software/data-export/) puts this under "developer assistance", but also gives the menu path to run the practice management export yourself. Ask which parts need help.

---

## An email to send any vendor

Copy this, fill in the brackets and send it to your account manager or support:

```text
Subject: Getting our own data out of [system]

We want to use our own practice data for reporting. Please tell us in writing:

1. Which product and version are we on, and which APIs work with it?
2. Can we read these, and through which route: appointments with status and
   booking date, no-shows, charges, payments, adjustments, refunds,
   referral source?
3. Does your FHIR API include appointments or billing? Please send the list
   of data it covers.
4. Can reports be scheduled, and sent to a secure folder (SFTP) instead of
   email? Which file formats?
5. Is there a read-only database, ODBC or data warehouse option?
6. How do we export everything for our whole practice? What format is it, how
   long does it take, and are billing, documents and images included?
7. Who has to approve access: us, you or both? What does a developer we hire
   need to sign?
8. What does each option cost, to set up and per month? Are there limits on
   how often we can ask for data?
```

**Don't put patient details in the email.** You don't need them to get an answer.

---

## Before anyone touches the data

- **Sign a BAA first.** Any company that stores or processes patient data for you needs a signed Business Associate Agreement. That includes hosting and AI tools. See [which AI vendors sign one](https://slashdev.io/hipaa-compliant-ai).
- **Ask for read-only access** if you only need reports.
- **Take only what you need.** A no-show report doesn't need diagnoses or notes.
- **Compare one month** with a report you already rely on before you trust a new dashboard.

---

## Common questions

**Who builds dashboards on top of our EHR?**
Three kinds of company: the EHR vendor itself, companies in the vendor's approved app marketplace, and independent development companies. Start with the vendor's own reports. If they don't answer your question, look at approved apps. A custom build makes sense when you need to join EHR data with something else, such as ad spend, phone calls or a second EHR. Slashdev is in the third group.

**Which of these systems publish their API prices?**
We found dollar amounts for three: NextGen Office, Open Dental and Dentrix. Dentrix publishes the set-up fee but not the monthly one. Others say a fee applies without saying how much, or say that certain APIs are free.

**Can I get appointments and billing from an EHR API?**
Often, but usually from the vendor's own API and not from FHIR. Tebra, Open Dental, Dentrix and DrChrono document both in public.

**Can I connect my EHR to Power BI, Tableau or Looker Studio?**
Usually with a step in between. Load the reports, export or API data into a secure database, then connect your dashboard tool to that. Elation and AdvancedMD document ways to query data with SQL, which can shorten the work. Every tool that touches patient data needs a BAA.

**Does Dentrix work with a cloud dashboard?**
Yes, with a small program installed in your office. Henry Schein One says the Dentrix API runs locally, so a local app or service has to pass the data to the cloud.

**Do I need the vendor's permission to use my own data?**
For API access, usually yes. Most vendors here ask developers to register or sign terms, and several ask the practice to switch the app on. Exports and built-in reports often need no outside approval.

**What if my system isn't here, or a box says "not found"?**
Send the [email above](#an-email-to-send-any-vendor). "Not found" only means we saw nothing public.

---

## Use the data

Everything in the tables comes from [`data/systems.json`](data/systems.json). The phrases we expect on each page are in [`data/sources.json`](data/sources.json). You need Python 3.10 or newer, and there's nothing to install.

```bash
git clone https://github.com/slashdevhq/ehr-data-access-directory.git
cd ehr-data-access-directory
python3 scripts/check_sources.py            # are the pages, phrases and quotes still there?
python3 -m unittest discover -s tests       # does the data follow our rules?
```

Each system has ten facts. Each fact has a status, a short note and its sources. To suggest a change, see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## How we check

- **Official pages only:** vendor sites, help centers and public PDFs, plus federal rules. No blog roundups or forum posts.
- **We didn't log in, sign up or ask for access.** Many vendors share more once you're a customer or approved developer.
- **We don't work around blocks.** athenahealth refused our automated visits, so its rows are "not checked". One Eaglesoft page and the federal product list did too.
- **We left out documents marked confidential,** even when a public page links to them.
- **A script checks every outside link in this README.** It opens each page and looks for a phrase we expect there, plus any sentence we quote. It treats "are you human?" pages as a failure. PDFs and a few pages that need a browser are listed for a person to check. A pass means the page is still there, not that every note was read again.
- **Some systems are thinner than others.** Epic, Oracle Health, DrChrono and Elation have more gaps.
- **What you can get depends on** your version, license, settings and contract.

**Found a mistake, or work at one of these companies?** [Tell us](CONTRIBUTING.md) and include a link to the public page. **This is general information, not legal advice.**

---

## Who makes this

**[Slashdev](https://slashdev.io) is an AI-first software development company.** We build dashboards, integrations and HIPAA-compliant software on top of the EHR a practice already uses. We sign a BAA before any patient data is shared.

| If you need | Start here |
|---|---|
| Reports and tools on top of your EHR | [EHR integration for physician groups](https://slashdev.io/healthcare/ehr-integration-ecw-athenahealth-nextgen) |
| To see which ads bring in patients | [Which marketing brings in patients](https://slashdev.io/healthcare/patient-ltv-attribution-physician-groups) |
| HIPAA software and a signed BAA | [How we build it](https://slashdev.io/healthcare/hipaa-compliant-software-baa) |

On eClinicalWorks? Start with [eClinicalWorks data access](https://slashdev.io/eclinicalworks-data-access). You can also read the [Blue Sky MD case study](https://slashdev.io/our-portfolio/blue-sky-md), or **[book a call](https://slashdev.io/book)**.

---

## License

The guide and data are under [CC BY 4.0](LICENSE): use them anywhere, with credit and a link to Slashdev. The code in `scripts/` and `tests/` is under the [MIT License](LICENSE-CODE).

Product names and trademarks belong to their owners. Being listed here doesn't mean a company endorses Slashdev or works with us.

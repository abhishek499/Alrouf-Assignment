# Automated RFQ Processing Workflow

This document outlines the automated workflow designed to handle incoming Request for Quotation (RFQ) emails. The system captures emails, processes data, and coordinates across multiple platforms including Google Sheets, Salesforce, Google Drive, and communication channels.

## Workflow Overview

The automation is triggered by incoming emails identified as RFQs. It then proceeds through a series of data extraction, logging, and notification steps.

![Zapier Automation Workflow](Task1.png)

### Goal
To streamline the RFQ process by:
1.  **Capturing** incoming RFQ emails.
2.  **Extracting** key fields (Item, Quantity, Location, Timeline).
3.  **Logging** the request to a Google Sheet.
4.  **Creating** a corresponding Opportunity in Salesforce (or robust mock).
5.  **Archiving** any attachments to Google Drive.
6.  **Auto-replying** to the client (in Arabic and English).
7.  **Alerting** the internal team via Slack/Teams.

## Detailed Steps

1.  **Trigger: New Email**
    *   **Source:** Gmail (or configured email provider)
    *   **Condition:** Subject contains "RFQ" (e.g., "RFQ — Streetlight Poles")
    *   **Example Input:**
        > **Subject:** RFQ — Streetlight Poles
        > **Body:** Hello Alrouf, please quote 120 pcs streetlight model ALR‑SL‑90W. Needed in Dammam within 4 weeks. Attach specs. Regards, Eng. Omar, +9665XXXX, omar@client.com

2.  **Data Extraction**
    *   The system parses the email body to extract:
        *   **Item:** Streetlight model ALR‑SL‑90W
        *   **Quantity:** 120 pcs
        *   **Location:** Dammam
        *   **Timeline:** 4 weeks
        *   **Contact:** Eng. Omar / omar@client.com

3.  **Google Sheets Logging**
    *   A new row is added to the [Master Tracking Sheet](https://docs.google.com/spreadsheets/d/1hJKy22XlZfpoqmv1hDuqzahXpbYmT3gci8dIdDgI-2I/edit?usp=sharing).
    *   **Fields Logged:** Date, Sender, Item Details, Quantity, Status (New).

4.  **CRM Integration (Salesforce)**
    *   A new Opportunity is created in Salesforce.
    *   **Output:** A JSON log of the interaction is generated.
    *   [View CRM Sample Log (JSON)](https://drive.google.com/file/d/1bje8bEBNNc-Ot4J5GVQG-L4PZSpzvUht/view?usp=sharing)

5.  **Attachment Archival**
    *   Email attachments (e.g., specs, drawings) are automatically uploaded to a designated Google Drive folder.

6.  **Client Auto-Reply**
    *   An automatic acknowledgement email is sent to the sender.
    *   **Languages:** Arabic and English.
    
    **English Support:**
    ![Auto-reply Sample](Autoreply%20sample.png)

    **Arabic Support:**
    ![Auto-reply Arabic Sample](Autoreply%20sample%20arabic.png)

7.  **Internal Alert**
    *   A notification is posted to the internal communication channel (Slack or Microsoft Teams) to alert the sales team of the new RFQ.

## Deliverables & Resources

*   **Process Blueprint:** See *Task1.png* above.
*   **Tracking Sheet:** [Google Sheet Link](https://docs.google.com/spreadsheets/d/1hJKy22XlZfpoqmv1hDuqzahXpbYmT3gci8dIdDgI-2I/edit?usp=sharing)
*   **CRM Log:** [JSON File Link](https://drive.google.com/file/d/1bje8bEBNNc-Ot4J5GVQG-L4PZSpzvUht/view?usp=sharing)

# Alrouf Assignment Documentation

This repository contains the solution for the Alrouf Assignment, divided into three distinct tasks. Below is an overview of each task with links to their detailed documentation.

## Project Structure

*   **/Task1**: RFQ → CRM Automation
*   **/Task2**: Quotation Microservice
*   **/Task3**: RAG Knowledge Base

---

## [Task 1: RFQ → CRM Automation](./Task1/Task1_Documentation.md)

**Goal:** Automate the processing of incoming RFQ emails to extract fields, log data to Google Sheets, create Opportunities in Salesforce, archive attachments, and send auto-replies.

**Key Features:**
*   **Email Capture:** Parses incoming RFQs for key details (Item, Quantity, Location).
*   **Data Logging:** Updates Google Sheets and Salesforce/CRM.
*   **File Management:** Archives attachments to Google Drive.
*   **Communication:** Auto-replies in Arabic/English and alerts internal teams via Slack/Teams.

[View Task 1 Documentation](./Task1/Task1_Documentation.md)

---

## [Task 2: Quotation Microservice](./Task2/README.md)

**Goal:** Develop a FastAPI microservice that generates quotes based on input JSON data.

**Key Features:**
*   **Endpoint:** `POST /quote`
*   **Logic:** Calculates line totals, grand totals, and margins.
*   **Output:** Returns calculations and a generated Arabic/English email draft.
*   **Tech Stack:** Python, FastAPI, Docker.

[View Task 2 Documentation](./Task2/README.md)

---

## [Task 3: RAG Knowledge Base](./Task3/README.md)

**Goal:** Build a simple Question & Answer system using Retrieval-Augmented Generation (RAG) over sample documents.

**Key Features:**
*   **Pipeline:** Ingest → Chunk → Embed → Index → Query.
*   **Capabilities:** Supports Arabic/English answers with source citations.
*   **Tech Stack:** Vector Database (FAISS/Chroma/pgvector), LLM Integration.

[View Task 3 Documentation](./Task3/README.md)

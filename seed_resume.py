import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi

load_dotenv()

uri = os.getenv("MONGODB_URI")
client = MongoClient(uri, server_api=ServerApi('1'))

db = client["job_fit_analyzer"]
collection = db["resume_chunks"]

resume_chunks = [
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "general",
        "version": "v1",
        "type": "summary",
        "title": "Professional Summary",
        "content": (
            "Full-stack software developer with hands-on experience designing, developing, and deploying "
            "applications across JavaScript, TypeScript, React, Python, and Node.js. Currently building Rubric, a "
            "Python/OpenAI API tool demonstrating applied AI engineering across serverless compute, structured "
            "data extraction, and document retrieval. Integrates AI development tools (Claude Code, Cursor) as "
            "a primary engineering workflow across architecture, debugging, and rapid prototyping. Quick to pick "
            "up new languages and frameworks. US Citizen with ability to obtain and maintain a Public Trust clearance."
        ),
        "skills": ["Python", "JavaScript", "TypeScript", "React", "Node.js", "OpenAI API", "serverless", "AI-assisted development"]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "general",
        "version": "v1",
        "type": "skills",
        "title": "Technical Skills",
        "content": (
            "Languages & Frameworks: JavaScript, TypeScript, React, Node.js, Python, HTML5, CSS3, Tailwind, SQL. "
            "Databases: MS SQL Server, PostgreSQL, Supabase, MongoDB. "
            "Cloud & Deployment: Netlify, Vercel, AWS, AWS Lambda, API Gateway, Google Cloud Platform, Heroku, serverless functions. "
            "Tools & Workflow: Git/GitHub, VS Code, Agile/Scrum, RESTful APIs, JSON, CI/CD Pipelines. "
            "Generative AI: Hands-on experience building with OpenAI API (function-calling, chat completions), "
            "Claude, Cursor, GitHub Copilot, V0. Applying AI-assisted workflows across architecture design, "
            "debugging, and rapid prototyping to accelerate delivery."
        ),
        "skills": [
            "JavaScript", "TypeScript", "React", "Node.js", "Python", "HTML5", "CSS3", "Tailwind", "SQL",
            "PostgreSQL", "MS SQL Server", "Supabase", "MongoDB",
            "AWS", "AWS Lambda", "API Gateway", "Netlify", "Vercel", "GCP", "Heroku", "serverless",
            "Git", "GitHub", "Agile", "Scrum", "REST APIs", "JSON", "CI/CD",
            "OpenAI API", "function-calling", "Claude", "Cursor", "GitHub Copilot"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "project",
        "title": "Rubric – Job-Fit Analyzer",
        "content": (
            "Built and deployed a full-stack job-fit analysis tool that extracts structured requirements from a "
            "job posting using OpenAI function-calling, retrieves resume content from a MongoDB knowledge base, "
            "and generates a structured gap and fit report. Backend is a modular Python service on AWS Lambda. "
            "Frontend is Next.js with TypeScript deployed on Vercel, behind a server-side proxy route that "
            "eliminates CORS without exposing Lambda to the client. "
            "Uses OpenAI function-calling to return validated JSON output from unstructured job postings. "
            "Designed the MongoDB Atlas knowledge base to store resume content as retrievable chunks for RAG-based retrieval. "
            "Maintained a structured PR-based development workflow on GitHub, with feature branches merged to main "
            "through pull requests across all development iterations."
        ),
        "skills": [
            "Python", "TypeScript", "OpenAI API", "function-calling", "MongoDB Atlas", "AWS", "AWS Lambda",
            "serverless", "Next.js", "Vercel", "RAG", "document retrieval", "JSON", "API Gateway"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "pima_county",
        "version": "v1",
        "type": "experience",
        "title": "IT Internship – Pima County ITD",
        "content": (
            "Independently designed and developed a full-stack asset tracking application in React and PostgreSQL "
            "to manage 15,000+ county IT assets with a normalized relational schema, full CRUD operations, "
            "client-side validation, and pre-flight duplicate detection. "
            "Maintained a PR-based Git workflow with feature branches and pull requests throughout the development lifecycle. "
            "Implemented Row Level Security policies and database-level constraints to enforce access control "
            "and data governance independent of application logic. "
            "Participated in cross-functional Agile workflows across warehouse, NOC, software, and operations teams. "
            "Authored SOPs, installation guides, and troubleshooting references, reducing onboarding time for new staff. "
            "Deployed to production on Vercel and presented to Pima County IT management; proposed for departmental adoption. "
            "Built CSV bulk import and export with conflict detection and live preview to replace manual entry for large datasets. "
            "Executed large-scale imaging and workstation deployments using MECM across 1,800+ countywide devices. "
            "Leveraged AI-assisted development tools (Claude, Cursor) throughout the build."
        ),
        "skills": [
            "React", "PostgreSQL", "SQL", "CRUD", "Row Level Security", "data governance",
            "Agile", "Scrum", "Vercel", "CI/CD", "MECM", "CSV import/export",
            "stakeholder communication", "technical documentation", "Claude", "Cursor"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "iron_johns",
        "version": "v1",
        "type": "experience",
        "title": "Freelance Web Developer – Iron John's Brewing",
        "content": (
            "Designed and developed a production website for a local business as sole developer, with ongoing "
            "iteration on architecture, design system, and responsive mobile-first layout. "
            "Configured a GitHub to Netlify CI/CD pipeline and established a scalable CSS design system "
            "using BEM methodology and CSS custom properties. "
            "Built a component injection system using vanilla JavaScript — shared elements live in single source "
            "files and are fetched dynamically so a single edit propagates site-wide. "
            "Integrated Google Maps JavaScript API with custom dark-mode styling, replacing an embedded iFrame "
            "for full programmatic control. "
            "Progressively simplified Maps API key security from an Express.js/Heroku proxy to a Netlify "
            "serverless function to client-side calls protected via Google Cloud domain restrictions. "
            "Managed client communication and incorporated stakeholder feedback."
        ),
        "skills": [
            "JavaScript", "Node.js", "Express.js", "Netlify", "CI/CD", "BEM", "CSS",
            "Google Maps API", "GCP", "serverless functions", "Heroku", "GitHub",
            "client communication", "mobile-first design", "responsive design"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "general",
        "version": "v1",
        "type": "background",
        "title": "Additional Background & Education",
        "content": (
            "Arizona State University – Full-Stack Web Development Bootcamp Certificate (2024). "
            "Cabrillo College – AS Psychology, AS Health Science, AS Liberal Arts and Science (2020). "
            "Background in high-volume hospitality as bartender, server, and barista — strong communicator, "
            "composed under pressure in fast-paced team-dependent environments."
        ),
        "skills": ["communication", "teamwork", "fast-paced environments", "full-stack web development"]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "skills",
        "title": "Testing – pytest and Mocking",
        "content": (
            "Wrote a pytest test suite for a modular Python backend covering extraction, retrieval, and synthesis modules. "
            "Used unittest.mock to mock external dependencies — OpenAI client and MongoDB collection — so tests run "
            "without real API calls, keeping the suite fast, free, and deterministic. "
            "Covered happy path, empty inputs, and no-match edge cases across all three modules. "
            "Applied the principle of testing code logic in isolation from external services."
        ),
        "skills": ["pytest", "testing", "unit testing", "mocking", "unittest.mock", "Python", "test coverage"]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "project",
        "title": "Backend Architecture – Modular Design and Dependency Injection",
        "content": (
            "Refactored a monolithic Lambda handler into a modular Python backend with separate modules for extraction, "
            "retrieval, and synthesis — each responsible for a single step in the pipeline. "
            "Injected the OpenAI client and MongoDB collection as dependencies rather than instantiating them inside "
            "each module, keeping modules testable in isolation and decoupled from infrastructure concerns. "
            "Applied separation of concerns as a guiding design principle across the backend architecture."
        ),
        "skills": [
            "software architecture", "modular design", "separation of concerns", "dependency injection",
            "Python", "AWS Lambda", "refactoring", "backend development"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "skills",
        "title": "AWS Infrastructure – Lambda, API Gateway, and IAM Configuration",
        "content": (
            "Configured end-to-end AWS infrastructure for a serverless Python application. "
            "Set up IAM roles with least-privilege permissions for Lambda execution. "
            "Packaged Python dependencies for Linux x86_64 to ensure compatibility with the Lambda runtime environment. "
            "Configured API Gateway with a $default route and CORS settings. "
            "Deployed and redeployed Lambda functions with updated handlers and environment variables. "
            "Troubleshot handler path configuration and runtime packaging issues independently."
        ),
        "skills": [
            "AWS", "AWS Lambda", "API Gateway", "IAM", "serverless", "cloud infrastructure",
            "Lambda deployment", "Python", "DevOps", "environment configuration"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "skills",
        "title": "OpenAI Function-Calling and Structured Output",
        "content": (
            "Implemented OpenAI function-calling to extract structured data from unstructured text. "
            "Defined tool schemas with typed parameters and required fields to enforce JSON output shape. "
            "Used tool_choice to force specific function calls rather than relying on model discretion. "
            "Parsed structured JSON arguments from tool call responses for use in downstream pipeline steps. "
            "Applied function-calling for both requirement extraction from job postings and fit report generation, "
            "ensuring consistent, validated output from each OpenAI call."
        ),
        "skills": [
            "OpenAI API", "function-calling", "structured output", "JSON", "AI engineering",
            "tool use", "prompt engineering", "LLM", "gpt-4.1-nano"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "general",
        "version": "v1",
        "type": "skills",
        "title": "AI-Assisted Development Methodology",
        "content": (
            "Uses Claude Code and Cursor as architectural collaborators across the full development lifecycle — "
            "system design, implementation, debugging, and iteration. "
            "Approaches AI assistance as a directed, iterative process: forming a complete mental model of the "
            "problem first, then using AI to pressure-test assumptions, surface blind spots, and generate "
            "implementation candidates. "
            "Evaluates AI-generated output before use — probing the reasoning behind decisions and understanding "
            "why code works rather than just that it works. "
            "Knows when to trust AI output and when to override it."
        ),
        "skills": [
            "Claude Code", "Cursor", "AI-assisted development", "GitHub Copilot",
            "prompt engineering", "AI workflow", "developer productivity", "Claude"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "rubric",
        "version": "v1",
        "type": "skills",
        "title": "Tailwind CSS v4 Design System and Design Tokens",
        "content": (
            "Designed a Tailwind CSS v4 design system for the Rubric frontend with named design tokens defined "
            "in globals.css as CSS custom properties — acting as a single source of truth for all UI colors "
            "and spacing across the application. "
            "Structured tokens to enforce visual consistency and make global style changes manageable from one location. "
            "Applied Tailwind v4 utility classes alongside the token system for rapid, consistent UI development."
        ),
        "skills": [
            "Tailwind CSS", "CSS", "design system", "design tokens", "CSS custom properties",
            "frontend development", "UI development", "Next.js", "TypeScript"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "pima_county",
        "version": "v1",
        "type": "experience",
        "title": "IT Support – Active Directory and Network Fundamentals",
        "content": (
            "Managed user accounts in Active Directory, including adding and removing users and "
            "administering access controls during onboarding and decommissioning workflows. "
            "Developed working knowledge of TCP/IP and DNS fundamentals through hands-on exposure "
            "in a large county IT environment with 1,800+ managed devices."
        ),
        "skills": [
            "Active Directory", "user management", "access control", "TCP/IP", "DNS",
            "IT support", "Windows", "network fundamentals", "help desk"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "Asset Tracker – Project Overview and Business Context",
        "content": (
            "Built a full-stack asset tracking SPA to address Pima County ITD's manual, multi-application process "
            "for tracking 15,000+ countywide IT assets. Identified the operational problem, scoped the solution, "
            "built it independently end-to-end — UI, data design, security policies, and production deployment — "
            "and demoed v1 to Pima County IT management. "
            "Not formally adopted but used to gather stakeholder requirements and define a v2 roadmap, demonstrating "
            "the ability to move a project from problem identification through delivery and stakeholder feedback."
        ),
        "skills": [
            "React", "PostgreSQL", "Supabase", "Vercel", "full-stack development",
            "stakeholder communication", "product thinking", "independent delivery", "problem solving"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "React Component Architecture – Asset Tracker",
        "content": (
            "Architected a React SPA with a flat component tree and no routing library. "
            "All application state owned and managed in App.jsx as a single source of truth — "
            "no Context API, Redux, or global state library. "
            "Props-down, callbacks-up data flow enforced throughout, keeping components predictable and testable. "
            "Component folder structure: each complex component gets its own subfolder with co-located CSS. "
            "App.jsx acts as the root controller, rendering conditionally based on modal and uploader flags "
            "and passing props and callbacks to all children."
        ),
        "skills": [
            "React", "component architecture", "SPA", "JavaScript", "frontend development",
            "state management", "props", "component design"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "React Hooks and State Management Patterns – Asset Tracker",
        "content": (
            "Built a custom hook (useAssets.js) that encapsulates all Supabase CRUD operations and exposes "
            "a clean interface — assets array, loading state, error state, and named CRUD functions — "
            "separating all data-fetching and mutation logic from the UI layer. "
            "Applied form state isolation in AssetModal: asset data is copied into local component state on open "
            "so edits remain local until explicitly saved, preventing race conditions and ghost edits on the table. "
            "Used an authoritative reload pattern — after any mutation, loadData() re-fetches from the database "
            "rather than patching local state optimistically, adopted after diagnosing a stale-state bug. "
            "Managed a toast notification queue in App.jsx triggered by CRUD outcomes across all components. "
            "Used useState extensively for form state, modal state, selection state, search query, and UI flags. "
            "Used useEffect for data loading on mount, outside-click detection, and cleanup on modal close."
        ),
        "skills": [
            "React", "hooks", "useState", "useEffect", "custom hooks", "state management",
            "JavaScript", "frontend development", "data fetching", "CRUD"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "Three-Layer Validation and Data Integrity – Asset Tracker",
        "content": (
            "Implemented a three-layer validation pipeline as independent lines of defense: "
            "client-side field validation, client-side duplicate pre-flight check, and database-level constraints. "
            "Duplicate detection on form submit compares asset_tag and serial_number against the full in-memory "
            "assets array before any database write, surfacing field-level error messages that identify the "
            "specific conflicting record. "
            "Implemented a hasAttemptedSubmit flag so field errors only render after the user attempts to submit, "
            "preventing premature error display during normal typing. "
            "All form inputs are trimmed and sanitized client-side before reaching the database layer. "
            "SQL trimming logic applied at the database level as a second line of defense. "
            "Built an error translation layer that maps raw Postgres and Supabase error codes to user-friendly "
            "strings, keeping database internals out of the UI."
        ),
        "skills": [
            "data validation", "data integrity", "form validation", "duplicate detection",
            "error handling", "PostgreSQL", "Supabase", "JavaScript", "React", "UX"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "CSV Bulk Import Pipeline – Asset Tracker",
        "content": (
            "Built a multi-step CSV bulk import pipeline to replace manual data entry for large asset datasets. "
            "Flow: file selection → PapaParse CSV parsing → live preview table → conflict detection comparing "
            "each incoming record's asset_tag and serial_number against existing database records → "
            "error banner listing specific conflicts → commit only clean records to the database. "
            "Built a matching CSV export modal that exports the current asset dataset as a downloadable file. "
            "Used PapaParse for client-side CSV parsing and transformHeader handling."
        ),
        "skills": [
            "CSV import", "CSV export", "PapaParse", "data pipeline", "conflict detection",
            "JavaScript", "React", "Supabase", "PostgreSQL", "data processing"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "Supabase and PostgreSQL with Row Level Security – Asset Tracker",
        "content": (
            "Designed a normalized relational PostgreSQL schema hosted on Supabase with hand-authored constraints "
            "and security policies. "
            "Enabled Row Level Security on the assets table and wrote RLS policies for the authenticated role "
            "covering SELECT, INSERT, UPDATE, and DELETE operations. "
            "Applied database-level unique constraints on asset_tag and serial_number as a defense layer "
            "independent of application logic. "
            "Organized backend SQL as numbered scripts — 01_schema.sql, 02_policies.sql, 03_seed.sql, "
            "04_queries.sql, 05_utilities.sql — for reproducibility and clear separation of concerns. "
            "Auth layer disabled for the public demo deployment; RLS policies authored and in place for "
            "production use. Architecture identified as a candidate for migration to Pima County's existing "
            "MS SQL Server infrastructure."
        ),
        "skills": [
            "PostgreSQL", "Supabase", "Row Level Security", "RLS", "SQL", "database design",
            "data governance", "schema design", "relational database", "MS SQL Server"
        ]
    },
    {
        "owner": "trevor",
        "doc_type": "resume",
        "source": "asset_tracker",
        "version": "v1",
        "type": "project",
        "title": "Debugging and Problem Resolution – Asset Tracker",
        "content": (
            "Diagnosed and resolved a double-save race condition in the form submission flow. "
            "Identified and fixed a stale optimistic UI state bug causing data inconsistency between the "
            "frontend and database — resolved by replacing optimistic local state patching with authoritative "
            "reloads via loadData(). "
            "Debugged a SQL syntax error in an RLS policy and a CSV transformHeader parsing bug causing "
            "field mapping failures on import. "
            "Resolved ghost error messages persisting on modal reopen due to state not cleaning up on close. "
            "Diagnosed case-sensitive filename issues causing Vercel build failures — Mac's case-insensitive "
            "filesystem masked the issue locally while Linux-based Vercel deployments failed. "
            "Removed dead code and stale debug logs across multiple components."
        ),
        "skills": [
            "debugging", "problem solving", "race conditions", "Vercel", "deployment",
            "troubleshooting", "SQL", "React", "JavaScript", "PostgreSQL"
        ]
    }
]

try:
    collection.delete_many({})
    result = collection.insert_many(resume_chunks)
    print(f"Inserted {len(result.inserted_ids)} resume chunks into 'resume_chunks' collection.")
except Exception as e:
    print(e)

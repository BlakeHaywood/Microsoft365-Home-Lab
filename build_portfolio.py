import os

# --- PROJECT CONFIGURATION ---
REPO_NAME = "Microsoft 365 Identity & Access Management Home Lab"
IMG_DIR = "screenshots"
OUTPUT = "README.md"

# --- COMMENTARY DATA ---
# This dictionary maps your screenshot numbers to professional descriptions.
walkthrough_data = {
    "01": {
        "title": "Bulk User Provisioning",
        "objective": "Initial onboarding of the B2B Technologies core team.",
        "commentary": "I began by bulk-adding users to the tenant. This ensures that all employees have a standardized identity within the organization from day one.",
        "security": "Applied **Identity Proofing** best practices by matching usernames to verified employee records."
    },
    "02": {
        "title": "M365 Admin Dashboard Review",
        "objective": "Centralized visibility into the organization's health.",
        "commentary": "The primary dashboard provides a 30,000-foot view of user management, billing, and service health.",
        "security": "Ensured only my admin account has access to this dashboard, maintaining a **Zero Trust** posture."
    },
    "05": {
        "title": "Selective License Assignment",
        "objective": "Provisioning specific product licenses to users.",
        "commentary": "I assigned the Microsoft 365 Business Basic license to users. This grants them professional email, Teams, and cloud storage.",
        "security": "Utilized **Just-Enough-Access (JEA)** by only assigning licenses required for their specific job functions."
    },
    "06": {
        "title": "Role-Based Access Control (RBAC)",
        "objective": "Defining administrative power limits.",
        "commentary": "For this user, I selected 'User (no admin center access)'. Most users should not have admin rights.",
        "security": "Enforced the **Principle of Least Privilege (PoLP)** by preventing unnecessary administrative sprawl."
    },
    "12": {
        "title": "User Deprovisioning (Termination)",
        "objective": "Securely removing an account from the active directory.",
        "commentary": "I deleted the Ash Ketchum account to simulate an employee departure.",
        "security": "Confirmed that the data is held for 30 days, allowing for a **Security Audit** if exfiltration is suspected."
    },
    "18": {
        "title": "Incident Response: Account Lockout",
        "objective": "Immediate containment of a compromised account.",
        "commentary": "In a real-world breach, I used the 'Block sign-in' feature to instantly kick an attacker out of all sessions.",
        "security": "This is a key **Incident Response** step. It stops the threat while preserving evidence for forensic analysis."
    },
    "22": {
        "title": "Mobile Device Management (MDM)",
        "objective": "Controlling corporate data on mobile endpoints.",
        "commentary": "I accessed the Exchange Admin Center to manage mobile devices connected to Bruce Earl's mailbox.",
        "security": "Prepared **Remote Wipe** capabilities to protect company data if a device is reported lost or stolen."
    },
    "23": {
        "title": "Email Forwarding Security Audit",
        "objective": "Configuring secure mail flow redirections.",
        "commentary": "I set up internal forwarding for Blake Haywood, ensuring the admin stays in the loop on communications.",
        "security": "Blocked **External Forwarding** to prevent Data Loss Prevention (DLP) violations."
    },
    "31": {
        "title": "Calendar Delegation (Admin Proxy)",
        "objective": "Managing an executive's schedule via a delegate account.",
        "commentary": "I successfully 'mounted' Bruce Earl's mailbox into my session to manage his calendar and tasks.",
        "security": "Demonstrated **Delegated Administration**, ensuring that I can assist users without ever needing their passwords."
    }
}

def generate_readme():
    if not os.path.exists(IMG_DIR):
        print(f"Error: Folder '{IMG_DIR}' not found. Place your images there.")
        return

    # Sort images to ensure they appear in the correct numerical order
    images = sorted([i for i in os.listdir(IMG_DIR) if i.lower().endswith(('.png', '.jpg'))])

    with open(OUTPUT, "w", encoding="utf-8") as f:
        # Header Section
        f.write(f"# {REPO_NAME}\n\n")
        f.write("## 📌 Project Overview\n")
        f.write("This laboratory environment documents the end-to-end configuration and security management of a Microsoft 365 tenant for **B2B Technologies**. It covers user lifecycle management, security incident response, and delegated administration.\n\n")

        # Table of Contents
        f.write("## 📑 Table of Contents\n")
        f.write("- [Objectives](#-objectives)\n")
        f.write("- [Tools Used](#-tools-used)\n")
        f.write("- [Step-by-Step Lab Walkthrough](#-step-by-step-lab-walkthrough)\n\n")

        f.write("## 🎯 Objectives\n")
        f.write("* Provision and manage M365 users and licenses.\n")
        f.write("* Enforce Principle of Least Privilege (PoLP) via RBAC.\n")
        f.write("* Implement Incident Response (IR) account lockout procedures.\n")
        f.write("* Manage Exchange Online security and calendar delegation.\n\n")

        f.write("## 🛠️ Tools Used\n")
        f.write("* Microsoft 365 Admin Center\n")
        f.write("* Exchange Admin Center\n")
        f.write("* Outlook Web App (OWA)\n\n")

        f.write("## 🚀 Step-by-Step Lab Walkthrough\n\n")

        # Generate each image section
        for img in images:
            num = img[:2] # Assumes files are named 01.png, 02.png...
            data = walkthrough_data.get(num, {
                "title": f"Step {num}", 
                "objective": "Administrative configuration.",
                "commentary": "Documenting M365 workflow.",
                "security": "Standard security protocols applied."
            })

            f.write(f"### {num}. {data['title']}\n")
            f.write(f"![{data['title']}]({IMG_DIR}/{img})\n\n")
            f.write(f"**Objective:** {data['objective']}\n\n")
            f.write(f"**What I am doing:** {data['commentary']}\n\n")
            f.write(f"**🔒 Security Best Practice:** {data['security']}\n\n")
            f.write("---\n\n")

        f.write("\n\n---\n*Created by Blake Gregory Haywood | B2B Technologies 2026*")

    print(f"Done! {OUTPUT} has been generated.")

if __name__ == "__main__":
    generate_readme()

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import requests

BACKEND_URL = "http://localhost:5000"

def get_emails(folder="inbox"):
    res = requests.get(f"{BACKEND_URL}/emails", params={"folder": folder})
    return res.json()

class EmailClientSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Client System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f4f8')
        
        # Data storage
        self.current_user = None
        self.emails = []
        self.folders = ['Work', 'Personal', 'Important']
        self.current_folder = 'inbox'
        self.selected_email = None
        
        # Show login screen
        self.show_login_screen()
    
    def show_login_screen(self):
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Login frame
        login_frame = tk.Frame(self.root, bg='white', padx=40, pady=40)
        login_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title
        title = tk.Label(login_frame, text="📧 Email Client System", 
                        font=('Arial', 24, 'bold'), bg='white', fg='#2563eb')
        title.pack(pady=(0, 10))
        
        subtitle = tk.Label(login_frame, text="Sign in to access your emails", 
                           font=('Arial', 11), bg='white', fg='#6b7280')
        subtitle.pack(pady=(0, 30))
        
        # Email input
        tk.Label(login_frame, text="Email Address", font=('Arial', 10), 
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        self.email_entry = tk.Entry(login_frame, font=('Arial', 12), 
                                     width=30, relief='solid', bd=1)
        self.email_entry.pack(pady=(0, 15))
        
        # Password input
        tk.Label(login_frame, text="Password", font=('Arial', 10), 
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        self.password_entry = tk.Entry(login_frame, font=('Arial', 12), 
                                       width=30, show='•', relief='solid', bd=1)
        self.password_entry.pack(pady=(0, 20))
        
        # Login button
        login_btn = tk.Button(login_frame, text="Sign In", font=('Arial', 12, 'bold'),
                             bg='#2563eb', fg='white', width=28, height=2,
                             cursor='hand2', relief='flat',
                             command=self.login)
        login_btn.pack()
        
        # Bind enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
    
    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if email and password:
            self.current_user = email
            self.initialize_demo_emails()
            self.show_main_interface()
        else:
            messagebox.showwarning("Login Failed", "Please enter email and password")
    
    def initialize_demo_emails(self):
        self.emails = [
            {
                'id': 1,
                'from': 'team@company.com',
                'to': self.current_user,
                'subject': 'Welcome to our Email Client!',
                'body': 'Thank you for using our modern email client system. This is a fully functional demo with a beautiful interface.',
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'read': False,
                'starred': False,
                'folder': 'inbox',
                'attachments': []
            },
            {
                'id': 2,
                'from': 'notifications@project.com',
                'to': self.current_user,
                'subject': 'Your Software Engineering Project',
                'body': 'Your email client system documentation is ready. This system demonstrates all core email functionalities including compose, send, receive, and organize.',
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'read': True,
                'starred': True,
                'folder': 'inbox',
                'attachments': ['project_doc.pdf']
            },
            {
                'id': 3,
                'from': 'admin@system.com',
                'to': self.current_user,
                'subject': 'System Features Overview',
                'body': 'This email client includes:\n• Send & Receive emails\n• Compose with attachments\n• Folder organization\n• Search functionality\n• Star important emails\n• Modern, responsive UI',
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'read': True,
                'starred': False,
                'folder': 'inbox',
                'attachments': []
            }
        ]
    
    def show_main_interface(self):
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f0f4f8')
        main_container.pack(fill='both', expand=True)
        
        # Sidebar
        self.create_sidebar(main_container)
        
        # Email list
        self.create_email_list(main_container)
        
        # Email detail
        self.create_email_detail(main_container)
    
    def create_sidebar(self, parent):
        sidebar = tk.Frame(parent, bg='white', width=250, relief='flat')
        sidebar.pack(side='left', fill='y', padx=(0, 1))
        sidebar.pack_propagate(False)
        
        # Header
        header = tk.Frame(sidebar, bg='white', pady=15, padx=15)
        header.pack(fill='x')
        
        tk.Label(header, text="📧 Mail", font=('Arial', 16, 'bold'), 
                bg='white', fg='#1f2937').pack(anchor='w')
        
        # Compose button
        compose_btn = tk.Button(header, text="✏️ Compose", font=('Arial', 11, 'bold'),
                               bg='#2563eb', fg='white', cursor='hand2',
                               relief='flat', command=self.show_compose_window)
        compose_btn.pack(fill='x', pady=(10, 0))
        
        # Navigation
        nav_frame = tk.Frame(sidebar, bg='white', pady=10)
        nav_frame.pack(fill='both', expand=True)
        
        # Inbox
        inbox_count = len([e for e in self.emails if e['folder'] == 'inbox' and not e['read']])
        self.create_nav_button(nav_frame, "📥 Inbox", 'inbox', inbox_count)
        
        # Starred
        self.create_nav_button(nav_frame, "⭐ Starred", 'starred')
        
        # Sent
        self.create_nav_button(nav_frame, "📤 Sent", 'sent')
        
        # Trash
        self.create_nav_button(nav_frame, "🗑️ Trash", 'trash')
        
        # Folders
        tk.Label(nav_frame, text="FOLDERS", font=('Arial', 9, 'bold'), 
                bg='white', fg='#6b7280').pack(anchor='w', padx=15, pady=(15, 5))
        
        for folder in self.folders:
            self.create_nav_button(nav_frame, f"📁 {folder}", folder)
        
        # Footer
        footer = tk.Frame(sidebar, bg='white', pady=15, padx=15)
        footer.pack(side='bottom', fill='x')
        
        tk.Label(footer, text=self.current_user, font=('Arial', 9), 
                bg='white', fg='#6b7280').pack(anchor='w')
        
        logout_btn = tk.Button(footer, text="🚪 Sign Out", font=('Arial', 10),
                              bg='white', fg='#dc2626', cursor='hand2',
                              relief='flat', command=self.logout)
        logout_btn.pack(fill='x', pady=(5, 0))
    
    def create_nav_button(self, parent, text, folder, count=0):
        btn_frame = tk.Frame(parent, bg='white')
        btn_frame.pack(fill='x', padx=10, pady=2)
        
        btn = tk.Button(btn_frame, text=text, font=('Arial', 10),
                       bg='white', fg='#374151', cursor='hand2',
                       relief='flat', anchor='w', padx=10, pady=8,
                       command=lambda: self.change_folder(folder))
        btn.pack(side='left', fill='x', expand=True)
        
        if count > 0:
            count_label = tk.Label(btn_frame, text=str(count), font=('Arial', 8, 'bold'),
                                  bg='#2563eb', fg='white', padx=6, pady=2)
            count_label.pack(side='right', padx=(0, 10))
        
        # Highlight if current folder
        if folder == self.current_folder:
            btn.configure(bg='#dbeafe', fg='#2563eb')
    
    def create_email_list(self, parent):
        list_frame = tk.Frame(parent, bg='white', width=400)
        list_frame.pack(side='left', fill='both', padx=(0, 1))
        list_frame.pack_propagate(False)
        
        # Header
        header = tk.Frame(list_frame, bg='white', pady=15, padx=15)
        header.pack(fill='x')
        
        tk.Label(header, text=self.current_folder.capitalize(), 
                font=('Arial', 18, 'bold'), bg='white', fg='#1f2937').pack(anchor='w')
        
        # Search
        search_frame = tk.Frame(header, bg='white')
        search_frame.pack(fill='x', pady=(10, 0))
        
        self.search_entry = tk.Entry(search_frame, font=('Arial', 10),
                                     relief='solid', bd=1)
        self.search_entry.pack(fill='x')
        self.search_entry.bind('<KeyRelease>', self.filter_emails)
        
        # Email list
        self.email_list_frame = tk.Frame(list_frame, bg='white')
        self.email_list_frame.pack(fill='both', expand=True)
        
        # Scrollbar
        canvas = tk.Canvas(self.email_list_frame, bg='white', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.email_list_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg='white')
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.refresh_email_list()
    
    def create_email_detail(self, parent):
        self.detail_frame = tk.Frame(parent, bg='white')
        self.detail_frame.pack(side='left', fill='both', expand=True)
        
        # Empty state
        empty_label = tk.Label(self.detail_frame, text="Select an email to view", 
                              font=('Arial', 14), bg='white', fg='#9ca3af')
        empty_label.place(relx=0.5, rely=0.5, anchor='center')
    
    def refresh_email_list(self):
        # Clear existing emails
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Filter emails
        filtered_emails = self.get_filtered_emails()
        
        if not filtered_emails:
            tk.Label(self.scrollable_frame, text="No emails here", 
                    font=('Arial', 12), bg='white', fg='#9ca3af').pack(pady=50)
            return
        
        # Display emails
        for email in filtered_emails:
            self.create_email_item(email)
    
    def get_filtered_emails(self):
        search_query = self.search_entry.get().lower() if hasattr(self, 'search_entry') else ''
        
        filtered = [e for e in self.emails if (
            (self.current_folder == 'inbox' and e['folder'] == 'inbox') or
            (self.current_folder == 'sent' and e['folder'] == 'sent') or
            (self.current_folder == 'starred' and e['starred']) or
            (self.current_folder == 'trash' and e['folder'] == 'trash') or
            (e['folder'] == self.current_folder)
        )]
        
        if search_query:
            filtered = [e for e in filtered if (
                search_query in e['subject'].lower() or
                search_query in e['from'].lower() or
                search_query in e['body'].lower()
            )]
        
        return filtered
    
    def create_email_item(self, email):
        item_frame = tk.Frame(self.scrollable_frame, 
                             bg='#eff6ff' if not email['read'] else 'white',
                             relief='solid', bd=1)
        item_frame.pack(fill='x', padx=5, pady=2)
        
        # Make clickable
        item_frame.bind('<Button-1>', lambda e: self.select_email(email))
        
        content = tk.Frame(item_frame, bg=item_frame['bg'], padx=15, pady=10)
        content.pack(fill='x')
        content.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Header row
        header_row = tk.Frame(content, bg=content['bg'])
        header_row.pack(fill='x')
        header_row.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Star button
        star_btn = tk.Button(header_row, text='⭐' if email['starred'] else '☆',
                            font=('Arial', 12), bg=content['bg'], fg='#fbbf24',
                            relief='flat', cursor='hand2',
                            command=lambda: self.toggle_star(email['id']))
        star_btn.pack(side='left', padx=(0, 10))
        
        # From/To
        from_text = email['to'] if self.current_folder == 'sent' else email['from']
        from_label = tk.Label(header_row, text=from_text, 
                             font=('Arial', 11, 'bold' if not email['read'] else 'normal'),
                             bg=content['bg'], fg='#1f2937')
        from_label.pack(side='left')
        from_label.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Date
        date_label = tk.Label(header_row, text=email['date'].split()[0], 
                             font=('Arial', 9), bg=content['bg'], fg='#6b7280')
        date_label.pack(side='right')
        date_label.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Subject
        subject_label = tk.Label(content, text=email['subject'], 
                                font=('Arial', 10, 'bold' if not email['read'] else 'normal'),
                                bg=content['bg'], fg='#374151', anchor='w')
        subject_label.pack(fill='x', pady=(5, 2))
        subject_label.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Body preview
        body_preview = email['body'][:80] + '...' if len(email['body']) > 80 else email['body']
        body_label = tk.Label(content, text=body_preview, 
                             font=('Arial', 9), bg=content['bg'], 
                             fg='#6b7280', anchor='w', wraplength=350)
        body_label.pack(fill='x')
        body_label.bind('<Button-1>', lambda e: self.select_email(email))
        
        # Attachments
        if email['attachments']:
            attach_label = tk.Label(content, text=f"📎 {len(email['attachments'])} attachment(s)", 
                                   font=('Arial', 8), bg=content['bg'], fg='#6b7280', anchor='w')
            attach_label.pack(fill='x', pady=(3, 0))
            attach_label.bind('<Button-1>', lambda e: self.select_email(email))
    
    def select_email(self, email):
        self.selected_email = email
        
        # Mark as read
        for e in self.emails:
            if e['id'] == email['id']:
                e['read'] = True
        
        self.show_email_detail()
        self.refresh_email_list()
    
    def show_email_detail(self):
        # Clear detail frame
        for widget in self.detail_frame.winfo_children():
            widget.destroy()
        
        if not self.selected_email:
            return
        
        email = self.selected_email
        
        # Header with actions
        action_bar = tk.Frame(self.detail_frame, bg='white', pady=10, padx=15)
        action_bar.pack(fill='x')
        
        tk.Button(action_bar, text="↩️ Reply", font=('Arial', 10),
                 bg='#f3f4f6', relief='flat', cursor='hand2',
                 command=lambda: self.reply_email(email)).pack(side='left', padx=2)
        
        tk.Button(action_bar, text="↪️ Forward", font=('Arial', 10),
                 bg='#f3f4f6', relief='flat', cursor='hand2',
                 command=lambda: self.forward_email(email)).pack(side='left', padx=2)
        
        tk.Button(action_bar, text="🗑️ Delete", font=('Arial', 10),
                 bg='#f3f4f6', relief='flat', cursor='hand2',
                 command=lambda: self.delete_email(email['id'])).pack(side='left', padx=2)
        
        # Content area with scrollbar
        content_frame = tk.Frame(self.detail_frame, bg='white')
        content_frame.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(content_frame, bg='white', highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=canvas.yview)
        scrollable = tk.Frame(canvas, bg='white')
        
        scrollable.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Email content
        content = tk.Frame(scrollable, bg='white', padx=20, pady=10)
        content.pack(fill='both', expand=True)
        
        # Subject
        tk.Label(content, text=email['subject'], font=('Arial', 20, 'bold'),
                bg='white', fg='#1f2937', wraplength=700, anchor='w').pack(fill='x', pady=(0, 15))
        
        # From/To info
        info_frame = tk.Frame(content, bg='white', pady=10)
        info_frame.pack(fill='x')
        
        tk.Label(info_frame, text=email['from'], font=('Arial', 12, 'bold'),
                bg='white', fg='#1f2937').pack(anchor='w')
        tk.Label(info_frame, text=f"to {email['to']}", font=('Arial', 10),
                bg='white', fg='#6b7280').pack(anchor='w')
        tk.Label(info_frame, text=email['date'], font=('Arial', 10),
                bg='white', fg='#6b7280').pack(anchor='w', pady=(5, 0))
        
        # Separator
        tk.Frame(content, bg='#e5e7eb', height=1).pack(fill='x', pady=15)
        
        # Body
        body_text = scrolledtext.ScrolledText(content, font=('Arial', 11),
                                              bg='white', fg='#374151',
                                              relief='flat', wrap='word',
                                              height=15)
        body_text.pack(fill='both', expand=True)
        body_text.insert('1.0', email['body'])
        body_text.configure(state='disabled')
        
        # Attachments
        if email['attachments']:
            tk.Frame(content, bg='#e5e7eb', height=1).pack(fill='x', pady=15)
            tk.Label(content, text="Attachments", font=('Arial', 12, 'bold'),
                    bg='white', fg='#1f2937').pack(anchor='w', pady=(0, 10))
            
            for attachment in email['attachments']:
                attach_frame = tk.Frame(content, bg='#f3f4f6', relief='solid', bd=1)
                attach_frame.pack(fill='x', pady=2)
                tk.Label(attach_frame, text=f"📎 {attachment}", font=('Arial', 10),
                        bg='#f3f4f6', fg='#374151', padx=10, pady=8).pack(anchor='w')
    
    def show_compose_window(self):
        compose_window = tk.Toplevel(self.root)
        compose_window.title("Compose Email")
        compose_window.geometry("700x600")
        compose_window.configure(bg='white')
        
        # Header
        header = tk.Frame(compose_window, bg='white', pady=15, padx=20)
        header.pack(fill='x')
        tk.Label(header, text="✏️ New Message", font=('Arial', 16, 'bold'),
                bg='white', fg='#1f2937').pack(anchor='w')
        
        # Form
        form = tk.Frame(compose_window, bg='white', padx=20)
        form.pack(fill='both', expand=True)
        
        # To
        tk.Label(form, text="To:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        to_entry = tk.Entry(form, font=('Arial', 11), relief='solid', bd=1)
        to_entry.pack(fill='x', pady=(0, 15))
        
        # Subject
        tk.Label(form, text="Subject:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        subject_entry = tk.Entry(form, font=('Arial', 11), relief='solid', bd=1)
        subject_entry.pack(fill='x', pady=(0, 15))
        
        # Body
        tk.Label(form, text="Message:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        body_text = scrolledtext.ScrolledText(form, font=('Arial', 11),
                                             relief='solid', bd=1,
                                             wrap='word', height=15)
        body_text.pack(fill='both', expand=True)
        
        # Buttons
        btn_frame = tk.Frame(compose_window, bg='white', pady=15, padx=20)
        btn_frame.pack(fill='x')
        
        tk.Button(btn_frame, text="📎 Attach", font=('Arial', 10),
                 bg='#f3f4f6', relief='flat', cursor='hand2',
                 padx=15, pady=8).pack(side='left')
        
        def send_email():
            to = to_entry.get().strip()
            subject = subject_entry.get().strip()
            body = body_text.get('1.0', 'end-1c').strip()
            
            if not to or not subject or not body:
                messagebox.showwarning("Incomplete", "Please fill all fields")
                return
            
            new_email = {
                'id': max([e['id'] for e in self.emails]) + 1 if self.emails else 1,
                'from': self.current_user,
                'to': to,
                'subject': subject,
                'body': body,
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'read': True,
                'starred': False,
                'folder': 'sent',
                'attachments': []
            }
            
            self.emails.insert(0, new_email)
            compose_window.destroy()
            self.current_folder = 'sent'
            self.show_main_interface()
            messagebox.showinfo("Success", "Email sent successfully!")
        
        tk.Button(btn_frame, text="📤 Send", font=('Arial', 11, 'bold'),
                 bg='#2563eb', fg='white', relief='flat', cursor='hand2',
                 padx=20, pady=8, command=send_email).pack(side='right')
    
    def reply_email(self, email):
        compose_window = tk.Toplevel(self.root)
        compose_window.title("Reply")
        compose_window.geometry("700x600")
        compose_window.configure(bg='white')
        
        # Similar to compose but with pre-filled data
        header = tk.Frame(compose_window, bg='white', pady=15, padx=20)
        header.pack(fill='x')
        tk.Label(header, text="↩️ Reply", font=('Arial', 16, 'bold'),
                bg='white', fg='#1f2937').pack(anchor='w')
        
        form = tk.Frame(compose_window, bg='white', padx=20)
        form.pack(fill='both', expand=True)
        
        tk.Label(form, text="To:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        to_entry = tk.Entry(form, font=('Arial', 11), relief='solid', bd=1)
        to_entry.insert(0, email['from'])
        to_entry.pack(fill='x', pady=(0, 15))
        
        tk.Label(form, text="Subject:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        subject_entry = tk.Entry(form, font=('Arial', 11), relief='solid', bd=1)
        subject_entry.insert(0, f"Re: {email['subject']}")
        subject_entry.pack(fill='x', pady=(0, 15))
        
        tk.Label(form, text="Message:", font=('Arial', 10),
                bg='white', fg='#374151').pack(anchor='w', pady=(0, 5))
        body_text = scrolledtext.ScrolledText(form, font=('Arial', 11),
                                             relief='solid', bd=1,
                                             wrap='word', height=15)
        body_text.insert('1.0', f"\n\n--- Original Message ---\nFrom: {email['from']}\n{email['body']}")
        body_text.pack(fill='both', expand=True)
        
        btn_frame = tk.Frame(compose_window, bg='white', pady=15, padx=20)
        btn_frame.pack(fill='x')
        
        def send_reply():
            new_email = {
                'id': max([e['id'] for e in self.emails]) + 1,
                'from': self.current_user,
                'to': to_entry.get(),
                'subject': subject_entry.get(),
                'body': body_text.get('1.0', 'end-1c'),
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'read': True,
                'starred': False,
                'folder': 'sent',
                'attachments': []
            }
            
            self.emails.insert(0, new_email)
            compose_window.destroy()
            messagebox.showinfo("Success", "Reply sent!")
        
        tk.Button(btn_frame, text="📤 Send Reply", font=('Arial', 11, 'bold'),
                 bg='#2563eb', fg='white', relief='flat', cursor='hand2',
                 padx=20, pady=8, command=send_reply).pack(side='right')
    
    def forward_email(self, email):
        # Similar to reply but with "Fwd:" subject
        self.show_compose_window()
    
    def toggle_star(self, email_id):
        for email in self.emails:
            if email['id'] == email_id:
                email['starred'] = not email['starred']
                break
        self.refresh_email_list()
    
    def delete_email(self, email_id):
        for email in self.emails:
            if email['id'] == email_id:
                email['folder'] = 'trash'
                break
        self.selected_email = None
        self.show_main_interface()
        messagebox.showinfo("Deleted", "Email moved to trash")
    
    def change_folder(self, folder):
        self.current_folder = folder
        self.selected_email = None
        self.show_main_interface()
    
    def filter_emails(self, event=None):
        self.refresh_email_list()
    
    def logout(self):
        self.current_user = None
        self.emails = []
        self.show_login_screen()

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = EmailClientSystem(root)
    root.mainloop()
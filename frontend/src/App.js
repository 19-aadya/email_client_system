import React, { useState, useEffect } from 'react';
import { Mail, Send, Inbox, Star, Trash2, FolderPlus, Search, Paperclip, X, Menu, LogOut, RefreshCw, Reply, Forward, Archive, Edit, Check } from 'lucide-react';

const EmailClient = () => {
  const [user, setUser] = useState(null);
  const [emails, setEmails] = useState([]);
  const [folders, setFolders] = useState(['Inbox', 'Sent', 'Starred', 'Trash', 'Archive']);
  const [selectedFolder, setSelectedFolder] = useState('Inbox');
  const [selectedEmail, setSelectedEmail] = useState(null);
  const [composing, setComposing] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [newFolderMode, setNewFolderMode] = useState(false);
  const [newFolderName, setNewFolderName] = useState('');
  
  const [loginForm, setLoginForm] = useState({ email: '', password: '' });
  const [composeForm, setComposeForm] = useState({
    to: '',
    subject: '',
    body: '',
    attachments: []
  });

  useEffect(() => {
    if (user) {
      loadDemoEmails();
    }
  }, [user, selectedFolder]);

  const loadDemoEmails = () => {
    const allEmails = [
      {
        id: 1,
        from: 'john.doe@company.com',
        to: user.email,
        subject: 'Project Update - Q4 2024',
        body: 'Hi team,\n\nI wanted to share the latest updates on our Q4 project. We\'ve made significant progress on the email client system and are on track for delivery.\n\nKey achievements:\n• Completed UI design\n• Implemented core functionality\n• Added search and filtering\n\nLet me know if you have any questions.\n\nBest regards,\nJohn',
        timestamp: new Date(Date.now() - 2 * 60 * 60 * 1000),
        read: false,
        starred: false,
        folder: 'Inbox',
        attachments: ['project_report.pdf']
      },
      {
        id: 2,
        from: 'sarah.smith@design.com',
        to: user.email,
        subject: 'Design Review Meeting - Tomorrow 2 PM',
        body: 'Hello,\n\nJust a reminder about our design review meeting scheduled for tomorrow at 2 PM. Please review the attached mockups before the meeting.\n\nAgenda:\n• Review new UI components\n• Discuss color scheme\n• Finalize typography\n\nSee you tomorrow!\n\nThanks,\nSarah',
        timestamp: new Date(Date.now() - 5 * 60 * 60 * 1000),
        read: true,
        starred: true,
        folder: 'Inbox',
        attachments: ['mockups.png', 'design_spec.pdf']
      },
      {
        id: 3,
        from: 'notifications@github.com',
        to: user.email,
        subject: '[GitHub] New pull request on your repository',
        body: 'A new pull request has been opened on your repository "email-client-system".\n\nTitle: Add attachment support\nAuthor: contributor123\nBranch: feature/attachments → main\n\nDescription:\nThis PR adds complete attachment support including file upload, download, and preview functionality.\n\nView pull request: https://github.com/your-repo/email-client-system/pull/42',
        timestamp: new Date(Date.now() - 24 * 60 * 60 * 1000),
        read: true,
        starred: false,
        folder: 'Inbox',
        attachments: []
      },
      {
        id: 4,
        from: user.email,
        to: 'team@company.com',
        subject: 'Weekly Status Report',
        body: 'Hi Team,\n\nPlease find this week\'s status report below:\n\nCompleted:\n• Email client UI implementation\n• Database integration\n• Search functionality\n\nIn Progress:\n• Attachment handling\n• Mobile responsiveness\n\nBlockers:\nNone\n\nRegards,\n' + user.name,
        timestamp: new Date(Date.now() - 48 * 60 * 60 * 1000),
        read: true,
        starred: false,
        folder: 'Sent',
        attachments: ['status_report.xlsx']
      },
      {
        id: 5,
        from: 'hr@company.com',
        to: user.email,
        subject: 'Team Building Event - Friday',
        body: 'Dear Team,\n\nWe\'re excited to announce our upcoming team building event this Friday!\n\nDetails:\n• Date: This Friday, 3 PM\n• Location: Company Rooftop\n• Activities: Games, BBQ, and networking\n\nPlease RSVP by Wednesday.\n\nLooking forward to seeing everyone there!\n\nBest,\nHR Team',
        timestamp: new Date(Date.now() - 72 * 60 * 60 * 1000),
        read: false,
        starred: false,
        folder: 'Inbox',
        attachments: []
      }
    ];

    const filtered = allEmails.filter(email => 
      email.folder === selectedFolder &&
      (searchQuery === '' || 
       email.subject.toLowerCase().includes(searchQuery.toLowerCase()) ||
       email.from.toLowerCase().includes(searchQuery.toLowerCase()) ||
       email.body.toLowerCase().includes(searchQuery.toLowerCase()))
    );

    setEmails(filtered);
  };

  const handleLogin = (e) => {
    e.preventDefault();
    if (loginForm.email && loginForm.password) {
      setUser({ 
        email: loginForm.email, 
        name: loginForm.email.split('@')[0].charAt(0).toUpperCase() + 
              loginForm.email.split('@')[0].slice(1).replace(/[._]/g, ' ')
      });
    }
  };

  const handleLogout = () => {
    setUser(null);
    setEmails([]);
    setSelectedEmail(null);
    setComposing(false);
    setLoginForm({ email: '', password: '' });
  };

  const handleSendEmail = (e) => {
    e.preventDefault();
    const newEmail = {
      id: Date.now(),
      from: user.email,
      to: composeForm.to,
      subject: composeForm.subject,
      body: composeForm.body,
      attachments: composeForm.attachments,
      timestamp: new Date(),
      read: true,
      starred: false,
      folder: 'Sent'
    };

    setEmails(prev => [...prev, newEmail]);
    setComposing(false);
    setComposeForm({ to: '', subject: '', body: '', attachments: [] });
    setSelectedFolder('Sent');
  };

  const handleReply = () => {
    setComposeForm({
      to: selectedEmail.from,
      subject: 'Re: ' + selectedEmail.subject,
      body: '\n\n--- Original Message ---\nFrom: ' + selectedEmail.from + '\n' + selectedEmail.body,
      attachments: []
    });
    setComposing(true);
    setSelectedEmail(null);
  };

  const handleForward = () => {
    setComposeForm({
      to: '',
      subject: 'Fwd: ' + selectedEmail.subject,
      body: '\n\n--- Forwarded Message ---\nFrom: ' + selectedEmail.from + '\nSubject: ' + selectedEmail.subject + '\n\n' + selectedEmail.body,
      attachments: selectedEmail.attachments
    });
    setComposing(true);
    setSelectedEmail(null);
  };

  const toggleStar = (emailId) => {
    setEmails(prev => prev.map(email => 
      email.id === emailId ? { ...email, starred: !email.starred } : email
    ));
  };

  const markAsRead = (emailId) => {
    setEmails(prev => prev.map(email => 
      email.id === emailId ? { ...email, read: true } : email
    ));
  };

  const deleteEmail = (emailId) => {
    const email = emails.find(e => e.id === emailId);
    if (email.folder === 'Trash') {
      setEmails(prev => prev.filter(e => e.id !== emailId));
    } else {
      setEmails(prev => prev.map(e => 
        e.id === emailId ? { ...e, folder: 'Trash' } : e
      ));
    }
    setSelectedEmail(null);
  };

  const moveToFolder = (emailId, folder) => {
    setEmails(prev => prev.map(email => 
      email.id === emailId ? { ...email, folder } : email
    ));
  };

  const createFolder = () => {
    if (newFolderName.trim() && !folders.includes(newFolderName.trim())) {
      setFolders(prev => [...prev, newFolderName.trim()]);
      setNewFolderName('');
      setNewFolderMode(false);
    }
  };

  const formatDate = (date) => {
    const now = new Date();
    const diff = now - new Date(date);
    const hours = Math.floor(diff / (1000 * 60 * 60));
    
    if (hours < 1) return 'Just now';
    if (hours < 24) return `${hours}h ago`;
    if (hours < 48) return 'Yesterday';
    return new Date(date).toLocaleDateString();
  };

  const getUnreadCount = (folder) => {
    return emails.filter(e => e.folder === folder && !e.read).length;
  };

  if (!user) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 flex items-center justify-center p-4">
        <div className="bg-white rounded-2xl shadow-2xl p-8 w-full max-w-md">
          <div className="text-center mb-8">
            <div className="bg-gradient-to-r from-blue-500 to-indigo-600 w-16 h-16 rounded-2xl flex items-center justify-center mx-auto mb-4">
              <Mail className="text-white" size={32} />
            </div>
            <h1 className="text-3xl font-bold text-gray-800 mb-2">Email Client</h1>
            <p className="text-gray-600">Sign in to access your emails</p>
          </div>

          <form onSubmit={handleLogin} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Email Address</label>
              <input
                type="email"
                value={loginForm.email}
                onChange={(e) => setLoginForm({...loginForm, email: e.target.value})}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition"
                placeholder="you@example.com"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Password</label>
              <input
                type="password"
                value={loginForm.password}
                onChange={(e) => setLoginForm({...loginForm, password: e.target.value})}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition"
                placeholder="••••••••"
                required
              />
            </div>

            <button
              type="submit"
              className="w-full bg-gradient-to-r from-blue-500 to-indigo-600 text-white py-3 rounded-lg font-semibold hover:from-blue-600 hover:to-indigo-700 transition shadow-lg"
            >
              Sign In
            </button>
          </form>

          <div className="mt-6 p-4 bg-blue-50 rounded-lg">
            <p className="text-sm text-gray-600 mb-2">Demo Account:</p>
            <p className="text-xs text-gray-500">Email: demo@email.com</p>
            <p className="text-xs text-gray-500">Password: (any password)</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="h-screen flex flex-col bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between shadow-sm">
        <div className="flex items-center gap-4">
          <button onClick={() => setSidebarOpen(!sidebarOpen)} className="lg:hidden">
            <Menu size={24} />
          </button>
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-r from-blue-500 to-indigo-600 w-10 h-10 rounded-lg flex items-center justify-center">
              <Mail className="text-white" size={20} />
            </div>
            <h1 className="text-2xl font-bold text-gray-800">Email Client</h1>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <div className="relative hidden md:block">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" size={20} />
            <input
              type="text"
              placeholder="Search emails..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none w-64"
            />
          </div>

          <button onClick={() => loadDemoEmails()} className="p-2 hover:bg-gray-100 rounded-lg transition">
            <RefreshCw size={20} className="text-gray-600" />
          </button>

          <div className="flex items-center gap-3 pl-4 border-l border-gray-200">
            <div className="text-right hidden sm:block">
              <p className="text-sm font-semibold text-gray-800">{user.name}</p>
              <p className="text-xs text-gray-500">{user.email}</p>
            </div>
            <button onClick={handleLogout} className="p-2 hover:bg-red-50 rounded-lg transition text-red-600">
              <LogOut size={20} />
            </button>
          </div>
        </div>
      </header>

      <div className="flex flex-1 overflow-hidden">
        {/* Sidebar */}
        <aside className={`${sidebarOpen ? 'w-64' : 'w-0'} bg-white border-r border-gray-200 transition-all duration-300 overflow-hidden flex flex-col`}>
          <div className="p-4">
            <button
              onClick={() => setComposing(true)}
              className="w-full bg-gradient-to-r from-blue-500 to-indigo-600 text-white px-4 py-3 rounded-lg font-semibold hover:from-blue-600 hover:to-indigo-700 transition flex items-center justify-center gap-2 shadow-lg"
            >
              <Edit size={20} />
              Compose
            </button>
          </div>

          <nav className="flex-1 overflow-y-auto px-2">
            {folders.map(folder => (
              <button
                key={folder}
                onClick={() => {
                  setSelectedFolder(folder);
                  setSelectedEmail(null);
                }}
                className={`w-full flex items-center justify-between px-4 py-3 rounded-lg mb-1 transition ${
                  selectedFolder === folder
                    ? 'bg-blue-50 text-blue-600 font-semibold'
                    : 'text-gray-700 hover:bg-gray-50'
                }`}
              >
                <div className="flex items-center gap-3">
                  {folder === 'Inbox' && <Inbox size={20} />}
                  {folder === 'Sent' && <Send size={20} />}
                  {folder === 'Starred' && <Star size={20} />}
                  {folder === 'Trash' && <Trash2 size={20} />}
                  {folder === 'Archive' && <Archive size={20} />}
                  {!['Inbox', 'Sent', 'Starred', 'Trash', 'Archive'].includes(folder) && <FolderPlus size={20} />}
                  <span>{folder}</span>
                </div>
                {getUnreadCount(folder) > 0 && (
                  <span className="bg-blue-500 text-white text-xs px-2 py-1 rounded-full">
                    {getUnreadCount(folder)}
                  </span>
                )}
              </button>
            ))}

            {newFolderMode ? (
              <div className="flex gap-2 px-4 py-2">
                <input
                  type="text"
                  value={newFolderName}
                  onChange={(e) => setNewFolderName(e.target.value)}
                  className="flex-1 px-2 py-1 border border-gray-300 rounded text-sm"
                  placeholder="Folder name"
                  autoFocus
                  onKeyPress={(e) => e.key === 'Enter' && createFolder()}
                />
                <button onClick={createFolder} className="text-green-600">
                  <Check size={18} />
                </button>
                <button onClick={() => setNewFolderMode(false)} className="text-gray-600">
                  <X size={18} />
                </button>
              </div>
            ) : (
              <button
                onClick={() => setNewFolderMode(true)}
                className="w-full flex items-center gap-3 px-4 py-3 text-gray-600 hover:bg-gray-50 rounded-lg mb-1 transition"
              >
                <FolderPlus size={20} />
                <span>New Folder</span>
              </button>
            )}
          </nav>
        </aside>

        {/* Main Content */}
        <main className="flex-1 flex overflow-hidden">
          {/* Email List */}
          {!selectedEmail && !composing && (
            <div className="flex-1 flex flex-col">
              <div className="bg-white border-b border-gray-200 px-6 py-4">
                <h2 className="text-xl font-semibold text-gray-800">{selectedFolder}</h2>
                <p className="text-sm text-gray-500">{emails.length} messages</p>
              </div>

              <div className="flex-1 overflow-y-auto">
                {emails.length === 0 ? (
                  <div className="flex flex-col items-center justify-center h-full text-gray-400">
                    <Inbox size={64} className="mb-4" />
                    <p className="text-lg">No emails in {selectedFolder}</p>
                  </div>
                ) : (
                  emails.map(email => (
                    <div
                      key={email.id}
                      onClick={() => {
                        setSelectedEmail(email);
                        markAsRead(email.id);
                      }}
                      className={`border-b border-gray-200 px-6 py-4 cursor-pointer transition ${
                        email.read ? 'bg-white hover:bg-gray-50' : 'bg-blue-50 hover:bg-blue-100'
                      }`}
                    >
                      <div className="flex items-start gap-4">
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            toggleStar(email.id);
                          }}
                          className="mt-1"
                        >
                          <Star
                            size={20}
                            className={email.starred ? 'fill-yellow-400 text-yellow-400' : 'text-gray-400'}
                          />
                        </button>

                        <div className="flex-1 min-w-0">
                          <div className="flex items-center justify-between mb-1">
                            <p className={`font-semibold truncate ${email.read ? 'text-gray-700' : 'text-gray-900'}`}>
                              {email.from}
                            </p>
                            <span className="text-xs text-gray-500 ml-2">{formatDate(email.timestamp)}</span>
                          </div>

                          <p className={`truncate mb-1 ${email.read ? 'text-gray-600' : 'text-gray-800 font-medium'}`}>
                            {email.subject}
                          </p>

                          <p className="text-sm text-gray-500 truncate">{email.body}</p>

                          {email.attachments.length > 0 && (
                            <div className="flex items-center gap-1 mt-2 text-xs text-gray-500">
                              <Paperclip size={14} />
                              <span>{email.attachments.length} attachment(s)</span>
                            </div>
                          )}
                        </div>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          )}

          {/* Email Detail */}
          {selectedEmail && !composing && (
            <div className="flex-1 flex flex-col bg-white">
              <div className="border-b border-gray-200 px-6 py-4 flex items-center justify-between">
                <button
                  onClick={() => setSelectedEmail(null)}
                  className="text-gray-600 hover:text-gray-800 flex items-center gap-2"
                >
                  <X size={20} />
                  <span>Back</span>
                </button>

                <div className="flex items-center gap-2">
                  <button onClick={handleReply} className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition flex items-center gap-2">
                    <Reply size={18} />
                    Reply
                  </button>
                  <button onClick={handleForward} className="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition flex items-center gap-2">
                    <Forward size={18} />
                    Forward
                  </button>
                  <button
                    onClick={() => toggleStar(selectedEmail.id)}
                    className="p-2 hover:bg-gray-100 rounded-lg transition"
                  >
                    <Star size={20} className={selectedEmail.starred ? 'fill-yellow-400 text-yellow-400' : 'text-gray-400'} />
                  </button>
                  <button
                    onClick={() => deleteEmail(selectedEmail.id)}
                    className="p-2 hover:bg-red-50 rounded-lg transition text-red-600"
                  >
                    <Trash2 size={20} />
                  </button>
                </div>
              </div>

              <div className="flex-1 overflow-y-auto p-6">
                <h2 className="text-2xl font-bold text-gray-800 mb-4">{selectedEmail.subject}</h2>

                <div className="flex items-center gap-4 mb-6 pb-6 border-b border-gray-200">
                  <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-indigo-600 rounded-full flex items-center justify-center text-white font-semibold">
                    {selectedEmail.from.charAt(0).toUpperCase()}
                  </div>
                  <div className="flex-1">
                    <p className="font-semibold text-gray-800">{selectedEmail.from}</p>
                    <p className="text-sm text-gray-500">to {selectedEmail.to}</p>
                  </div>
                  <span className="text-sm text-gray-500">{new Date(selectedEmail.timestamp).toLocaleString()}</span>
                </div>

                <div className="prose max-w-none">
                  <p className="whitespace-pre-wrap text-gray-700 leading-relaxed">{selectedEmail.body}</p>
                </div>

                {selectedEmail.attachments.length > 0 && (
                  <div className="mt-6 pt-6 border-t border-gray-200">
                    <p className="font-semibold text-gray-700 mb-3">Attachments ({selectedEmail.attachments.length})</p>
                    <div className="space-y-2">
                      {selectedEmail.attachments.map((file, idx) => (
                        <div key={idx} className="flex items-center gap-3 p-3 bg-gray-50 rounded-lg">
                          <Paperclip size={20} className="text-gray-500" />
                          <span className="flex-1 text-sm text-gray-700">{file}</span>
                          <button className="text-blue-600 text-sm hover:underline">Download</button>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Compose Email */}
          {composing && (
            <div className="flex-1 flex flex-col bg-white">
              <div className="border-b border-gray-200 px-6 py-4 flex items-center justify-between">
                <h2 className="text-xl font-semibold text-gray-800">New Message</h2>
                <button
                  onClick={() => {
                    setComposing(false);
                    setComposeForm({ to: '', subject: '', body: '', attachments: [] });
                  }}
                  className="text-gray-600 hover:text-gray-800"
                >
                  <X size={24} />
                </button>
              </div>

              <form onSubmit={handleSendEmail} className="flex-1 flex flex-col overflow-hidden">
                <div className="p-6 space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">To</label>
                    <input
                      type="email"
                      value={composeForm.to}
                      onChange={(e) => setComposeForm({...composeForm, to: e.target.value})}
                      className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none"
                      placeholder="recipient@example.com"
                      required
                    />
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Subject</label>
                    <input
                      type="text"
                      value={composeForm.subject}
                      onChange={(e) => setComposeForm({...composeForm, subject: e.target.value})}
                      className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none"
                      placeholder="Email subject"
                      required
                    />
                  </div>

                  <div className="flex-1">
                    <label className="block text-sm font-medium text-gray-700 mb-2">Message</label>
                    <textarea
                      value={composeForm.body}
                      onChange={(e) => setComposeForm({...composeForm, body: e.target.value})}
                      className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none resize-none"
                      rows={12}
                      placeholder="Write your message here..."
                      required
                    />
                  </div>

                  {composeForm.attachments.length > 0 && (
                    <div className="space-y-2">
                      <p className="text-sm font-medium text-gray-700">Attachments:</p>
                      {composeForm.attachments.map((file, idx) => (
                        <div key={idx} className="flex items-center gap-2 p-2 bg-gray-50 rounded">
                          <Paperclip size={16} />
                          <span className="text-sm flex-1">{file}</span>
                          <button
                            type="button"
                            onClick={() => setComposeForm({
                              ...composeForm,
                              attachments: composeForm.attachments.filter((_, i) => i !== idx)
                            })}
                            className="text-red-600 hover:text-red-700"
                          >
                            <X size={16} />
                          </button>
                        </div>
                      ))}
                    </div>
                  )}
                </div>

                <div className="border-t border-gray-200 px-6 py-4 flex items-center justify-between bg-gray-50">
                  <button
                    type="button"
                    className="flex items-center gap-2 px-4 py-2 text-gray-700 hover:bg-gray-200 rounded-lg transition"
                  >
                    <Paperclip size={20} />
                    <span>Attach File</span>
                  </button>

                  <button
                    type="submit"
                    className="bg-gradient-to-r from-blue-500 to-indigo-600 text-white px-6 py-2 rounded-lg font-semibold hover:from-blue-600 hover:to-indigo-700 transition flex items-center gap-2 shadow-lg"
                  >
                    <Send size={20} />
                    Send Email
                  </button>
                </div>
              </form>
            </div>
          )}
        </main>
      </div>
    </div>
  );
};

export default EmailClient;
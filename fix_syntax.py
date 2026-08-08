import os

app_dir = "/working_dir/c_b65f869719c3cbe7/unimind/src/app"

# 1. Fix admin/page.tsx
p_admin_page = os.path.join(app_dir, "admin/page.tsx")
with open(p_admin_page, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace(
    'style={{ height:  }} className="w-1/2 bg-sky-600 rounded-t-md hover:bg-sky-500 transition-all" title={}',
    'style={{ height: `${d.users}%` }} className="w-1/2 bg-sky-600 rounded-t-md hover:bg-sky-500 transition-all" title={`${d.users} طالب`}'
)
c = c.replace(
    'style={{ height:  }} className="w-1/2 bg-purple-600 rounded-t-md hover:bg-purple-500 transition-all" title={}',
    'style={{ height: `${d.ai}%` }} className="w-1/2 bg-purple-600 rounded-t-md hover:bg-purple-500 transition-all" title={`${d.ai} طلب AI`}'
)

with open(p_admin_page, "w", encoding="utf-8") as f:
    f.write(c)

# 2. Fix admin/universities/page.tsx
p_admin_uni = os.path.join(app_dir, "admin/universities/page.tsx")
with open(p_admin_uni, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace(
    'className={}',
    'className={`px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all ${activeTab === tab.id ? "bg-sky-600 text-white shadow" : "bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-300 hover:bg-slate-200"}`}'
)

with open(p_admin_uni, "w", encoding="utf-8") as f:
    f.write(c)

# 3. Fix admin/users/page.tsx
p_admin_users = os.path.join(app_dir, "admin/users/page.tsx")
with open(p_admin_users, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace("fetch()", 'fetch("/api/admin/users?" + params.toString())')
c = c.replace("setMsg();", 'setMsg("تم التحديث بنجاح");')
c = c.replace(
    "const res = await fetch(, { method: 'DELETE' });",
    'const res = await fetch(`/api/admin/users?userId=${userId}`, { method: \'DELETE\' });'
)
c = c.replace(
    'className={}',
    'className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${u.status === "active" ? "bg-emerald-100 text-emerald-800" : u.status === "disabled" ? "bg-amber-100 text-amber-800" : "bg-rose-100 text-rose-800"}`}'
)

with open(p_admin_users, "w", encoding="utf-8") as f:
    f.write(c)

# 4. Fix groups/page.tsx
p_groups = os.path.join(app_dir, "groups/page.tsx")
with open(p_groups, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace("const res = await fetch();", 'const res = await fetch("/api/groups?" + params.toString());')
c = c.replace("href={}", 'href={`/groups/${group.id}`}')

with open(p_groups, "w", encoding="utf-8") as f:
    f.write(c)

# 5. Fix groups/[id]/page.tsx
p_group_id = os.path.join(app_dir, "groups/[id]/page.tsx")
with open(p_group_id, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace("const res = await fetch();", 'const res = await fetch(`/api/groups/${groupId}`);')
c = c.replace("const res = await fetch(, {", 'const res = await fetch(`/api/groups/${groupId}/messages`, {')
c = c.replace(
    "handlePinMessage = async (text: string) => {\n    try {\n      const res = await fetch(, {",
    'handlePinMessage = async (text: string) => {\n    try {\n      const res = await fetch(`/api/groups/${groupId}/pin`, {'
)
c = c.replace(
    "handleMemberAction = async (targetUserId: string, action: string) => {\n    try {\n      const res = await fetch(, {",
    'handleMemberAction = async (targetUserId: string, action: string) => {\n    try {\n      const res = await fetch(`/api/groups/${groupId}/members`, {'
)
c = c.replace("router.push();", 'router.push(`/chat?recipientId=${userId}`);')
c = c.replace("className={}", 'className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all ${activeTab === "chat" ? "bg-sky-600 text-white" : "text-slate-400 hover:text-white"}`}', 1)
c = c.replace("className={}", 'className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all ${activeTab === "members" ? "bg-sky-600 text-white" : "text-slate-400 hover:text-white"}`}', 1)
c = c.replace("className={}", 'className={`flex flex-col ${isMe ? "items-end" : "items-start"}`}', 1)
c = c.replace("className={}", 'className={`p-3.5 rounded-2xl max-w-lg text-xs relative group ${isMe ? "bg-sky-600 text-white rounded-tl-none" : "bg-slate-800 text-slate-100 rounded-tr-none"}`}', 1)
c = c.replace("className={}", 'className={`absolute top-2 ${isMe ? "-left-8" : "-right-8"} hidden group-hover:flex items-center gap-1 bg-slate-900 border border-slate-800 p-1 rounded-lg shadow-lg`}', 1)

with open(p_group_id, "w", encoding="utf-8") as f:
    f.write(c)

# 6. Fix (student)/quizzes/exam/page.tsx
p_exam = os.path.join(app_dir, "(student)/quizzes/exam/page.tsx")
if os.path.exists(p_exam):
    with open(p_exam, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace("className={}", 'className={`p-4 rounded-xl border text-xs cursor-pointer transition-all ${selectedAnswers[currentQIndex] === idx ? "bg-sky-600/20 border-sky-500 text-sky-300 font-bold" : "bg-slate-950 border-slate-800 hover:border-slate-700 text-slate-300"}`}')
    with open(p_exam, "w", encoding="utf-8") as f:
        f.write(c)

print("All syntax repairs applied successfully via Python script!")

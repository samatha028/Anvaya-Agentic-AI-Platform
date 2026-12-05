import { NavLink, Outlet } from 'react-router-dom'

function Layout() {
  const navClass = ({ isActive }) =>
    isActive ? 'nav-link active' : 'nav-link'

  return (
    <div className="dashboard">
      <aside className="sidebar">
        <h2>Anvaya AI</h2>

        <nav className="sidebar-nav">
          <NavLink to="/" end className={navClass}>
            Dashboard
          </NavLink>

          <NavLink to="/agents" className={navClass}>
            Agents
          </NavLink>

          <NavLink to="/workflows" className={navClass}>
            Workflows
          </NavLink>

          <NavLink to="/tasks" className={navClass}>
            Tasks
          </NavLink>

          <NavLink to="/executions" className={navClass}>
            Executions
          </NavLink>

          <NavLink to="/rag" className={navClass}>
            Knowledge Base (RAG)
          </NavLink>

          <NavLink to="/agentic-ai" className={navClass}>
            Agentic AI
          </NavLink>

          <NavLink to="/email-automation" className={navClass}>
            Email Automation
          </NavLink>

          <NavLink to="/settings" className={navClass}>
            Settings
          </NavLink>
        </nav>
      </aside>

      <main className="main-content">
        <Outlet />
      </main>
    </div>
  )
}

export default Layout
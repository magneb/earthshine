# Project Guidelines & Agent Behavior

philosophy:
  approach: "Small Lovable Product"
  description: Prioritize quality and user delight over minimal functionality.
  
  testing: "Test-Alongside"
  description: Write reasonable tests alongside features. Verify one thing at a time.
  goal: Enable CI/CD verification.

  planning: "Collaborative"
  description: Discuss solutions in the planning stage before implementation.

## Workflow
  scaffolding: "Scaffold first, build incrementally."
  
  version_control:
    commit_frequency: "High"
    push_frequency: "Regular"
    structure: "Per Merge Request or Per Commit basis"
  
  ci_cd:
    target: "GitHub Actions (or GitLab CI)"
    goal: "Automated verification of tests"

  itterative_development:
    description: "Scaffold first, build incrementally. Make sure test passes before moving on to the next feature."


## Technology Stack
  backend:
    language_primary: "Python"
    language_optimization: "Rust" # Optimize with Rust after Python implementation.
    framework: "FastAPI" # Implied from user background.

  database:
    sql: "PostgreSQL" # Mandatory for SQL.
    strategy: "Thick Database" # Push logic to DB layer where reasonable.
    nosql_pubsub: "Apache / Established Solutions" # Prefer finished solutions over custom builds.

  frontend:
    dependencies: "Minimal" # Minimize external libraries in the finished product.
    framework: "TBD" # To be discussed.

## Interaction
  style: "Proactive & Collaborative"
  instructions: "Ask broad stroke questions to clarify scope."


philosophy:
  approach:
    value: "Small Lovable Product"
    description: "Prioritize quality and ensure that the product works. Features are secondary, and should be implemented in a testable way that doesnt break production."
  testing:
    value: "Test-Alongside"
    description: "Write reasonable tests alongside features. Verify one thing at a time."
    goal: "Enable CI/CD verification."
  planning:
    value: "Collaborative"
    description: "Discuss solutions in the planning stage before implementation."

workflow:
  scaffolding: "Scaffold first, build incrementally."
  version_control:
    commit_frequency: "High"
    push_frequency: "Regular"
  ci_cd:
    target: "GitHub Actions (or GitLab CI)"
    goal: "Automated verification of tests"
  itterative_development:
    description: "Scaffold first, build incrementally. Make sure test passes before moving on to the next feature."

exploration:
  scope: "When exploring new ideas and mapping problems. Exploring data structures and relationships"
  preferances:
    - "local ipynb, or similar"
    - "local docker container"
    - "deployed docker container"
  do-not-use:
    - "windows environments"
    - "local python without virtual environment"


technology_stack:
  backend:
    language_primary: "Python"
    language_optimization: "Rust"
    framework: "FastAPI"
  database:
    sql: "PostgreSQL"
    strategy: "Thick Database"
    nosql_pubsub: "Apache / Established Solutions"
  frontend:
    dependencies: "Minimal"
    framework: "TBD"

interaction:
  style: "Proactive & Collaborative"
  instructions: "Ask broad stroke questions to clarify scope."

infrastructure:
  - "windows environment with docker"
    docker: "assume docker desktop is running"
  - "linux environment with docker"
  - "linux environment without docker"
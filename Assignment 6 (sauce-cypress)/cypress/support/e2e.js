import './commands'

// Prevent uncaught exceptions in AUT from failing tests (optional)
Cypress.on('uncaught:exception', (err, runnable) => {
  return false
})

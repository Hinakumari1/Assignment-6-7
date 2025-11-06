import loginPage from '../pages/login.page'

Cypress.Commands.add('login', (username, password) => {
  loginPage.visit()
  loginPage.login(username, password)
})

Cypress.Commands.add('loginFromFixture', (fixtureKey) => {
  cy.fixture('users').then(users => {
    const u = users[fixtureKey]
    cy.login(u.username, u.password)
  })
})

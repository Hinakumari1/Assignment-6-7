import loginPage from '../pages/login.page'

describe('Login tests - SauceDemo', () => {
  beforeEach(() => {
    loginPage.visit()
  })

  it('Automate login failure scenario - locked out user', () => {
    cy.fixture('users').then(users => {
      const u = users.lockedUser
      loginPage.login(u.username, u.password)
      loginPage.errorMessage()
        .should('be.visible')
        .and('contain.text', 'Sorry, this user has been locked out')
    })
  })

  it('Automate login success flow and homepage validation', () => {
    cy.fixture('users').then(users => {
      const u = users.validUser
      cy.login(u.username, u.password)

      // Validate URL
      cy.url().should('include', '/inventory.html')

      // Validate title and some elements on homepage
      cy.get('.title').should('have.text', 'Products')
      // Ensure product list is visible and contains items
      cy.get('.inventory_list').should('be.visible')
      cy.get('.inventory_item').should('have.length.greaterThan', 0)
    })
  })
})

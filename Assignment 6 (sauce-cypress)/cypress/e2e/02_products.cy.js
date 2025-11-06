import inventoryPage from '../pages/inventory.page'

describe('Products / Inventory tests', () => {
  beforeEach(() => {
    // Use custom command to login from fixture
    cy.loginFromFixture('validUser')
    cy.url().should('include', '/inventory.html')
  })

  it('Automate product navigation: validate product list and count', () => {
    inventoryPage.productNames().should('have.length.greaterThan', 0)
    inventoryPage.productItems().first().should('be.visible')
  })

  it('Open product details and validate product info', () => {
    const product = 'Sauce Labs Backpack'
    inventoryPage.openProductDetails(product)
    cy.url().should('include', 'inventory-item.html')
    cy.get('.inventory_details_name').should('have.text', product)
    cy.get('[data-test="back-to-products"]').click()
    cy.url().should('include', '/inventory.html')
  })

  it('Add a product to cart and verify cart badge', () => {
    const product = 'Sauce Labs Backpack'
    inventoryPage.addProductToCartByName(product)
    inventoryPage.cartBadge().should('be.visible').and('have.text', '1')
  })

  it('Sort products by price (low to high) and validate ordering', () => {
    inventoryPage.sortSelect().select('Price (low to high)')

    // Grab prices and assert they're sorted ascending
    cy.get('.inventory_item_price').then($prices => {
      const nums = [...$prices].map(el => parseFloat(el.innerText.replace('$', '')))
      const sorted = [...nums].sort((a, b) => a - b)
      expect(nums).to.deep.equal(sorted)
    })
  })
})

class InventoryPage {
  title() {
    return cy.get('.title')
  }

  productItems() {
    return cy.get('.inventory_item')
  }

  productNames() {
    return cy.get('.inventory_item_name')
  }

  productPrices() {
    return cy.get('.inventory_item_price')
  }

  sortSelect() {
    return cy.get('[data-test="product_sort_container"]')
  }

  cartBadge() {
    return cy.get('.shopping_cart_badge')
  }

  addProductToCartByName(productName) {
    cy.contains('.inventory_item', productName)
      .find('button')
      .click()
  }

  openProductDetails(productName) {
    cy.contains('.inventory_item_name', productName).click()
  }

  openCart() {
    cy.get('.shopping_cart_link').click()
  }
}

export default new InventoryPage()

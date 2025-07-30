var mix = {
  methods: {
    getBanners() {
      this.getData("/api/banners")
        .then(data => {
          this.banners = data;
        })
        .catch(() => {
          this.banners = [];
          console.warn("Ошибка при получении баннеров");
        });
    },
    getPopularProducts() {
      this.getData("/api/products/popular")
        .then(data => {
          this.popularCards = data;
        })
        .catch((error) => {
          this.popularCards = [];
          console.warn("Ошибка при получении популярных товаров");
        });
    },
    getLimitedProducts() {
      this.getData("/api/products/limited")
        .then(data => {
          this.limitedCards = data;
        })
        .catch(() => {
          this.limitedCards = [];
          console.warn("Ошибка при получении лимитированных товаров");
        });
    },
    getData(url) {
      return fetch(url).then(response => {
        if (!response.ok) {
          throw new Error("Ошибка сети");
        }
        return response.json();
      });
    }
  },
  mounted() {
    this.getBanners();
    this.getPopularProducts();
    this.getLimitedProducts();
  },
  data() {
    return {
      banners: [],
      popularCards: [],
      limitedCards: []
    };
  }
};

new Vue({
  el: ".Middle",
  mixins: [mix],
  delimiters: ["${", "}$"],
});

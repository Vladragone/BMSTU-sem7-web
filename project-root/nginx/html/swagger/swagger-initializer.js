window.onload = function() {

  window.ui = SwaggerUIBundle({
    // FIX: Swagger берёт API JSON отсюда
    url: "/api/v1/v3/api-docs",

    dom_id: '#swagger-ui',
    deepLinking: true,

    presets: [
      SwaggerUIBundle.presets.apis,
      SwaggerUIStandalonePreset
    ],

    plugins: [
      SwaggerUIBundle.plugins.DownloadUrl
    ],

    layout: "StandaloneLayout"
  });

};

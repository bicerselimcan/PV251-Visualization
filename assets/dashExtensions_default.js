window.dashExtensions = Object.assign({}, window.dashExtensions, {
    default: {
        function0: function(feature, layer) {
            if (feature.properties && feature.properties.NAME_1) {
                layer.bindTooltip(feature.properties.NAME_1, {
                    permanent: false,
                    sticky: true,
                    direction: "auto",
                    className: "leaflet-region-tooltip"
                });
            }
        },
        function1: function(feature, context) {
            const {
                classes,
                colorscale,
                style,
                colorProp
            } = context.hideout;
            const value = feature.properties[colorProp];
            var styleCopy = Object.assign({}, style);
            for (let i = 0; i < classes.length; ++i) {
                if (value > classes[i]) {
                    styleCopy.fillColor = colorscale[i];
                }
            }
            return styleCopy;
        }
    }
});
document.addEventListener('DOMContentLoaded', () => {
    console.log("DOM fully loaded and parsed.");

    const geojsonToKoreanName = {
        "Gangwon-do": "강원특별자치도",
        "Gyeonggi-do": "경기도",
        "Chungcheongnam-do": "충청남도",
        "Chungcheongbuk-do": "충청북도",
        "Jeollanam-do": "전라남도",
        "Jeollabuk-do": "전라북도",
        "Gyeongsangnam-do": "경상남도",
        "Gyeongsangbuk-do": "경상북도",
        "Seoul": "서울특별시",
        "Busan": "부산광역시",
        "Incheon": "인천광역시",
        "Daegu": "대구광역시",
        "Gwangju": "광주광역시",
        "Daejeon": "대전광역시",
        "Ulsan": "울산광역시",
        "Sejong": "세종특별자치시",
        "Jeju": "제주특별자치도"
    };

    const map = L.map('map').setView([36.5, 127.5], 7);
    map.setMaxZoom(18);
    map.setMinZoom(7);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);

    let geojsonLayer;
    fetch('/static/geojson/korea_admin.geojson')
        .then(response => response.json())
        .then(data => {
            geojsonLayer = L.geoJSON(data, {
                style: {
                    color: '#3388ff',
                    weight: 2,
                    fillOpacity: 0.1
                },
                onEachFeature: (feature, layer) => {
                    const nameEnglish = feature.properties.NAME_1;
                    const nameKorean = geojsonToKoreanName[nameEnglish] || nameEnglish;

                    layer.bindTooltip(nameKorean);
                    layer.on('click', () => fetchRegionInfo(nameKorean));
                }
            }).addTo(map);
        })
        .catch(error => console.error('Error loading GeoJSON:', error));

    const searchInput = document.getElementById('search-input');
    const searchButton = document.getElementById('search-button');

    function searchRegion() {
        const input = searchInput.value.trim();
        if (!input) {
            alert("검색어를 입력하세요.");
            return;
        }
        console.log(`Searching for region: ${input}`);
        fetchRegionInfo(input);
    }

    function createPieChart(type, regionName, regionValue, totalValue, totalRegionName, chartId) {
        const ctx = document.getElementById(chartId).getContext('2d');
    
        // 기존 차트가 있으면 삭제
        if (window[chartId] && typeof window[chartId].destroy === 'function') {
            window[chartId].destroy();
        }
    
        // 새 차트 생성
        window[chartId] = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: [regionName, totalRegionName],
                datasets: [{
                    data: [regionValue, totalValue - regionValue],
                    backgroundColor: ["#4CAF50", "#FFC107"]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'bottom'
                    },
                    tooltip: {
                        callbacks: {
                            label: (tooltipItem) => {
                                const value = tooltipItem.raw;
                                const percentage = ((value / totalValue) * 100).toFixed(2);
                                return `${tooltipItem.label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
    }
    
    // fetchRegionInfo 함수에서 차트 생성 호출
    function fetchRegionInfo(regionName) {
        fetch(`/get-region-info/?region_name=${encodeURIComponent(regionName)}`)
            .then(response => response.json())
            .then(data => {
                const infoBox = document.getElementById('info-content');
                if (data.success) {
                    const { city, extent, total_extent, population, total_population, mascot, tree, flower, bird, total_region_extent_name, total_region_population_name, population_top5, area_top5 } = data.data;
    
                    infoBox.innerHTML = `
                        <strong>이름:</strong> ${city}<br>
                        <strong>면적:</strong> ${extent} km²<br>
                        <strong>인구:</strong> ${population} 명<br>
                        <strong>마스코트:</strong> ${mascot}<br>
                        <strong>시목:</strong> ${tree}<br>
                        <strong>시화:</strong> ${flower}<br>
                        <strong>시조:</strong> ${bird}
                    `;
    
                    createPieChart("면적", city, extent, total_extent, total_region_extent_name, 'area-pie-chart');
                    createPieChart("인구", city, population, total_population, total_region_population_name, 'population-pie-chart');
                    createBarChart('population-bar-chart', population_top5, 'population', '인구 (명)');
                    createBarChart('area-bar-chart', area_top5, 'extent', '면적 (km²)');
                } else {
                    infoBox.innerHTML = data.error || "해당 지역 정보를 가져올 수 없습니다.";
                }
            })
            .catch(error => console.error("Error fetching region info:", error));
    }
    
    function createBarChart(canvasId, data, valueKey, label) {
        const ctx = document.getElementById(canvasId).getContext('2d');
    
        // 기존 차트가 있으면 삭제
        if (window[canvasId] && typeof window[canvasId].destroy === 'function') {
            window[canvasId].destroy();
        }
    
        // 새 차트 생성
        window[canvasId] = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.map(item => item.city),
                datasets: [{
                    label: label,
                    data: data.map(item => item[valueKey]),
                    backgroundColor: 'rgba(54, 162, 235, 0.6)',
                    borderColor: 'rgba(54, 162, 235, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                scales: {
                    y: {
                        beginAtZero: true
                    }
                },
                responsive: true
            }
        });
    }
    
    

    searchButton.addEventListener('click', searchRegion);

    searchInput.addEventListener('keydown', function (event) {
        if (event.key === "Enter") {
            event.preventDefault();
            searchRegion();
        }
    });
});

(() => {
  const products = [
    {
      id: "dell-latitude-5420",
      name: "Dell Latitude 5420 Laptop",
      brand: "Dell",
      category: "laptops",
      categoryLabel: "Laptops",
      price: 34999,
      referencePrice: 78000,
      condition: "Like New",
      warranty: "6-month demo warranty",
      availability: "In stock - 4 units",
      image: "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Dell Latitude business laptop",
      specs: ["Intel Core i5-1145G7", "16 GB DDR4 RAM", "512 GB NVMe SSD", "14-inch Full HD display", "Windows 11 Pro"],
      wear: "Minor keyboard shine only. Screen, chassis, ports and battery were checked.",
      description: "A compact business laptop with strong performance for office work, study and everyday multitasking.",
      added: 11
    },
    {
      id: "hp-elitebook-840-g8",
      name: "HP EliteBook 840 G8 Laptop",
      brand: "HP",
      category: "laptops",
      categoryLabel: "Laptops",
      price: 32499,
      referencePrice: 75000,
      condition: "Good",
      warranty: "3-month demo warranty",
      availability: "In stock - 3 units",
      image: "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "HP EliteBook laptop",
      specs: ["Intel Core i5-1135G7", "16 GB DDR4 RAM", "512 GB NVMe SSD", "14-inch Full HD display", "Windows 11 Pro"],
      wear: "Light scuffs on the base and a small mark near the hinge. Fully tested.",
      description: "A reliable refurbished business laptop with a lightweight build and all-day productivity features.",
      added: 10
    },
    {
      id: "dell-optiplex-3070",
      name: "Dell OptiPlex 3070 Desktop",
      brand: "Dell",
      category: "desktops",
      categoryLabel: "Desktop Computers",
      price: 24999,
      referencePrice: 48000,
      condition: "Good",
      warranty: "3-month demo warranty",
      availability: "In stock - 5 units",
      image: "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Dell OptiPlex desktop computer",
      specs: ["Intel Core i5-9500", "16 GB DDR4 RAM", "512 GB SSD", "Intel UHD 630 graphics", "Windows 11 Pro"],
      wear: "Small scratches on the case. No dents, and all USB and display ports work.",
      description: "A tested compact desktop for office tasks, browsing, accounts and light creative work.",
      added: 9
    },
    {
      id: "dell-ultrasharp-u2720q",
      name: "Dell UltraSharp U2720Q Monitor",
      brand: "Dell",
      category: "monitors",
      categoryLabel: "Monitors",
      price: 18499,
      referencePrice: 39999,
      condition: "Like New",
      warranty: "6-month demo warranty",
      availability: "In stock - 2 units",
      image: "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Dell 27-inch computer monitor",
      specs: ["27-inch 4K IPS panel", "3840 x 2160 resolution", "USB-C 90W power delivery", "DisplayPort and HDMI", "Height-adjustable stand"],
      wear: "Excellent panel with no dead pixels. Tiny mark on the stand, visible only up close.",
      description: "A sharp 4K monitor suited to design, spreadsheets, coding and a clean multi-device desk.",
      added: 8
    },
    {
      id: "keychron-k2",
      name: "Keychron K2 Mechanical Keyboard",
      brand: "Keychron",
      category: "keyboards",
      categoryLabel: "Keyboards",
      price: 3499,
      referencePrice: 8999,
      condition: "Good",
      warranty: "3-month demo warranty",
      availability: "In stock - 7 units",
      image: "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1595225476474-87563907a212?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Keychron mechanical keyboard",
      specs: ["Wireless Bluetooth 5.1", "75% layout", "Hot-swappable switches", "RGB backlight", "Mac and Windows compatible"],
      wear: "Light keycap shine on frequently used keys. All switches and Bluetooth functions work.",
      description: "A compact wireless mechanical keyboard with a tactile feel and flexible device switching.",
      added: 7
    },
    {
      id: "logitech-mx-master-3s",
      name: "Logitech MX Master 3S Mouse",
      brand: "Logitech",
      category: "mouse",
      categoryLabel: "Mouse",
      price: 4499,
      referencePrice: 9995,
      condition: "Like New",
      warranty: "6-month demo warranty",
      availability: "In stock - 6 units",
      image: "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Logitech wireless mouse",
      specs: ["8K DPI sensor", "Quiet click buttons", "MagSpeed scroll wheel", "Bluetooth and USB receiver", "Rechargeable battery"],
      wear: "No visible wear. Smooth scrolling, buttons and battery charging were tested.",
      description: "A precise ergonomic wireless mouse built for long work sessions and fast document navigation.",
      added: 6
    },
    {
      id: "crucial-ddr4-16gb",
      name: "Crucial 16 GB DDR4 RAM",
      brand: "Crucial",
      category: "ram",
      categoryLabel: "RAM",
      price: 2499,
      referencePrice: 5500,
      condition: "Good",
      warranty: "3-month demo warranty",
      availability: "In stock - 12 units",
      image: "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "DDR4 computer memory module",
      specs: ["16 GB capacity", "DDR4-3200", "260-pin SODIMM", "1.2V operating voltage", "Laptop compatible"],
      wear: "Clean contacts and intact clips. Memory stability was tested with diagnostic software.",
      description: "A tested DDR4 memory upgrade for compatible laptops that need smoother multitasking.",
      added: 5
    },
    {
      id: "samsung-970-evo-plus",
      name: "Samsung 970 EVO Plus 1 TB SSD",
      brand: "Samsung",
      category: "ssd",
      categoryLabel: "SSD and Hard Drives",
      price: 6999,
      referencePrice: 12999,
      condition: "Like New",
      warranty: "6-month demo warranty",
      availability: "In stock - 8 units",
      image: "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Samsung solid-state drive",
      specs: ["1 TB NVMe capacity", "PCIe Gen 3 x4", "Up to 3,500 MB/s read", "M.2 2280 form factor", "Health checked"],
      wear: "No physical marks. SMART health and read/write performance were checked.",
      description: "A fast tested NVMe SSD for a responsive laptop or desktop upgrade.",
      added: 4
    },
    {
      id: "zotac-gtx-1660-super",
      name: "Zotac GTX 1660 Super Graphics Card",
      brand: "Zotac",
      category: "graphics",
      categoryLabel: "Graphics Cards",
      price: 18999,
      referencePrice: 29999,
      condition: "Fair",
      warranty: "1-month demo warranty",
      availability: "In stock - 2 units",
      image: "https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Zotac graphics card",
      specs: ["6 GB GDDR6 memory", "192-bit memory interface", "HDMI and DisplayPort", "Single-slot cooling", "Full-load tested"],
      wear: "Visible fan dust and a small edge scratch. Cooling and display output were tested.",
      description: "A capable tested graphics card for 1080p gaming and light creative workloads.",
      added: 3
    },
    {
      id: "tp-link-archer-ax10",
      name: "TP-Link Archer AX10 Wi-Fi Router",
      brand: "TP-Link",
      category: "networking",
      categoryLabel: "Networking Devices",
      price: 2799,
      referencePrice: 5499,
      condition: "Good",
      warranty: "3-month demo warranty",
      availability: "In stock - 9 units",
      image: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "TP-Link Wi-Fi router",
      specs: ["Wi-Fi 6 AX1500", "4 Gigabit LAN ports", "Dual-band wireless", "Parental controls", "Easy setup app"],
      wear: "Minor surface marks on the antennas. Wi-Fi, Ethernet and reset functions were checked.",
      description: "A reliable Wi-Fi 6 router for faster streaming, gaming and everyday household connectivity.",
      added: 2
    },
    {
      id: "anker-usb-c-hub",
      name: "Anker 7-in-1 USB-C Hub",
      brand: "Anker",
      category: "accessories",
      categoryLabel: "Computer Accessories",
      price: 1499,
      referencePrice: 4499,
      condition: "Fair",
      warranty: "1-month demo warranty",
      availability: "In stock - 10 units",
      image: "https://images.unsplash.com/photo-1625948515291-69613efd103f?auto=format&fit=crop&w=720&q=85",
      gallery: [
        "https://images.unsplash.com/photo-1625948515291-69613efd103f?auto=format&fit=crop&w=1100&q=85",
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1100&q=85"
      ],
      alt: "Anker USB-C connectivity hub",
      specs: ["HDMI output", "USB-C power delivery", "2 x USB-A ports", "SD and microSD readers", "Ethernet port"],
      wear: "Light scratches on the casing and cable. Every port and the HDMI output were tested.",
      description: "A versatile USB-C hub that adds display, storage, network and charging connections.",
      added: 1
    }
  ];

  const money = new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0
  });

  const createProductCard = (product) => {
    const card = document.createElement("article");
    card.className = "product-card catalog-card";
    card.dataset.category = product.category;
    card.dataset.name = `${product.name} ${product.brand} ${product.categoryLabel}`.toLocaleLowerCase();
    card.dataset.price = String(product.price);
    card.dataset.added = String(product.added);
    card.innerHTML = `
      <div class="product-image product-image-lilac">
        <span class="product-badge">${product.condition === "Like New" ? "LIKE NEW" : product.condition.toUpperCase()}</span>
        <button class="favorite-button" type="button" aria-label="Save ${product.name}" aria-pressed="false"><i class="bi bi-heart"></i></button>
        <img src="${product.image}" alt="${product.alt}" loading="lazy">
      </div>
      <div class="product-info">
        <span class="product-category">${product.categoryLabel.toUpperCase()}</span>
        <h3>${product.name}</h3>
        <span class="product-brand">${product.brand} · Sample product</span>
        <div class="product-meta">
          <span class="condition"><i class="bi bi-circle-fill"></i> ${product.condition}</span>
          <span class="product-warranty"><i class="bi bi-shield-check"></i> ${product.warranty}</span>
        </div>
        <div class="product-purchase">
          <div><strong>${money.format(product.price)}</strong>${product.referencePrice ? `<del>${money.format(product.referencePrice)}</del>` : ""}</div>
          <button class="add-button" type="button" data-product="${product.name}" data-price="${product.price}" data-condition="${product.condition}" data-category="${product.categoryLabel}" aria-label="Add ${product.name} to bag"><i class="bi bi-plus-lg"></i></button>
        </div>
        <a class="details-link" href="product-details.html?id=${product.id}">View details <i class="bi bi-arrow-right"></i></a>
      </div>`;
    return card;
  };

  window.SecondHandTechCatalog = { products, money, createProductCard };
})();

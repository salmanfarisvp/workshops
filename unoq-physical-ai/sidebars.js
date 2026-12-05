// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  workshopSidebar: [
    {type: 'doc', id: 'intro', label: '⚡ Overview'},
    {type: 'doc', id: 'before-you-arrive', label: '🎒 Before You Arrive'},
    {
      type: 'category',
      label: '🧭 Sessions',
      collapsed: false,
      items: [
        'arduino-uno-q',
        'intro-to-ai',
        'edge-impulse',
        'train-your-model',
        'led-alert',
      ],
    },
    {type: 'doc', id: 'take-home', label: '🏠 Take-Home Project'},
    {type: 'doc', id: 'troubleshooting', label: '🛠️ Troubleshooting'},
  ],
};

export default sidebars;

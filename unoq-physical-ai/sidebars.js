// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  workshopSidebar: [
    {type: 'doc', id: 'intro', label: '⚡ Overview'},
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
        'final-project',
      ],
    },
  ],
};

export default sidebars;

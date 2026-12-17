dsfinnmotion.com redesign: Readymag build
==========================================

What is here
  dsf.js      The whole site (Index, Work, Bio, seven case studies) as one script.
  media/      The files the script loads that are not already on Readymag:
              finn.svg (wordmark), forest.mp4 + forest.jpg (Bio background),
              orbit-*.mp4 + orbit-*.jpg (the four film loops on the Index orbit).

How to host it
  Put dsf.js and the media folder, side by side, on any static host you control.
  GitHub Pages: new public repository > upload dsf.js and media/ > Settings > Pages > deploy from main.
  Netlify: drag this whole folder onto app.netlify.com/drop.
  The host must allow the files to be read from another site (GitHub Pages and Netlify both do).

How it reaches Readymag
  One line in the project's Code Editor, in the "before </BODY>" box:
      <script src="https://YOUR-HOST/dsf.js"></script>
  Send Claude the address of dsf.js and it will add that line to the unpublished copy and check it.

Good to know
  - Your current Readymag pages stay underneath. If the script ever fails to load, visitors see the old site.
  - Stills load from your Readymag project's own image storage at full quality. Keep the original project.
  - Films play muted and looping: Readymag-hosted ones stream, YouTube and Vimeo ones are embedded.
  - The orbit loops in media/ are low-resolution captures. Replace them with real clips using the same file names.
  - To change the design later, the canvas is the source; the script is rebuilt from it.

### Hi, I'm Nikos 👋

At [QRBIT](https://github.com/qrbit-labs) I build open-source software for telescopes and
satellite tracking, from Python control loops down to C++ mount drivers and Arduino firmware.
I write about the hardware side at [Sky Workbench](https://skyworkbench.com).

#### Projects

- **[OpenPOGS](https://github.com/qrbit-labs/openpogs)**: closed-loop satellite tracking for portable
  optical ground stations. A fork of ESA's pypogs with INDI support, a simulator and tests.
- **[indi-sattrack-simulator](https://github.com/qrbit-labs/indi-sattrack-simulator)**: an INDI driver
  that simulates an alt-az mount with signed axis rates, for testing tracking software without hardware.
- **[EQ-3 GoTo firmware](https://github.com/karampitsos/eq3-goto-firmware)**: Arduino LX200 firmware
  that turns a motorised Bresser EQ-3 into a GoTo mount for KStars/Ekos.
- **[phos](https://pypi.org/project/phos/)**: reads raw8 spectrometer files straight into Python.

#### Upstream contributions

- **INDI**: [custom tracking rates for LX200 OnStep](https://github.com/indilib/indi/pull/2543) (merged),
  [custom tracking with signed axis rates for Celestron GPS](https://github.com/indilib/indi/pull/2591) (in review)
- **INDI docs**: [Celestron GPS custom tracking and horizontal coordinates](https://github.com/indilib/drivers-docs/pull/79) (merged)
- **OnStepX**: [Arduino UNO R4 WiFi support with the CNC Shield V3](https://github.com/hjd1964/OnStepX/pull/132) (merged)

#### Latest from Sky Workbench

<!-- skyworkbench:start -->
- [Bresser EQ-3 to GoTo, part 2: from spinning motors to a GoTo mount](https://skyworkbench.com/posts/eq3-goto-part-2/) (2026-10-20)
- [Bresser EQ-3 to GoTo, part 1: motors, belts and the first spin](https://skyworkbench.com/posts/eq3-goto-part-1/) (2026-10-20)
<!-- skyworkbench:end -->

Python · C++ · Arduino · INDI · astropy/skyfield ·
[LinkedIn](https://www.linkedin.com/in/nkarampitsos/)

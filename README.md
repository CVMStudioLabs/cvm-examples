# CVM examples

Open a project's `project.json` in [CVM Studio](https://github.com/CVMStudioLabs/cvm/releases).
Each folder stands alone. Copy one to your projects directory to start experimenting.
The initial collection works with the 0.1.0 SDK.

| Project | What to try |
| --- | --- |
| [Resistor](desktop/resistor) | Enter 220 and check the color bands. |
| [Parts](desktop/parts) | Change the number of kits and inspect the order total. |
| [Maze](desktop/maze) | Set a breakpoint in the solver and watch the shortest path emerge. |
| [Thermometer](pico2/thermometer) | Run the Pico 2 simulator and follow the TMP102 disconnect and recovery on the SSD1306. |

## Verify from a source build

Run `python3 check.py ../cvm/bin` against a built SDK on Linux.
The checks use temporary copies of each project in both Debug and Release.
No hardware is required.

These starter projects come from [CVM v0.1.0](https://github.com/CVMStudioLabs/cvm/tree/v0.1.0/examples).
The SDK keeps its offline starter copies. Add new companion projects here
with a relative manifest, source, expected output and any simulation trace.
See the [MIT license](LICENSE).

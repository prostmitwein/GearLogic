# GearLogic Speed Test
#### Video Demo: [ <URL HERE>](https://youtu.be/QP6lbPb__Co)
#### Description:

GearLogic is a simple Pygame based application that simulates evaluating vehicle physics depending on various gears, acceleration bounds, capabilities, and gear shifting mechanisms. This project was inspired by my fascination with formula 1's gear shifting. You may notice that the actual output frames have no text and that is because a particular section of the pygame library is still incompatible with my systems python version. I have included the text in the code though which should ideally make reviewing it much easier. 

1. **project.py**: This is the core logic and interface implementation, built to be easily tested minus the display elements. It includes component logic, input processing logic and rendering visual queues.

2. **test_project.py**: Tests the various sub-functions included in `project.py`. Uses PyTest and mocks inputs without launching a visual application to successfully trace speed variations.

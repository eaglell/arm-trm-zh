##### ​J1.2.560 System

##### J1.2.560 System

<div>

    // System Registers
    // ================
    constant MAX_VL : VecLen = 2048;
    constant MAX_PL : PredLen = 256;
    constant ZT0_LEN : integer{} = 512;
    var _Z : array [[32]] of bits(MAX_VL);
    var _P : array [[16]] of bits(MAX_PL);
    var _FFR : bits(MAX_PL);

</div>

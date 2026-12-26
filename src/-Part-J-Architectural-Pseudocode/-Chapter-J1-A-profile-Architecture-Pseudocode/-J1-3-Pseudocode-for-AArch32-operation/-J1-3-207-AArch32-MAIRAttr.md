##### ​J1.3.207 AArch32_MAIRAttr

##### J1.3.207 AArch32_MAIRAttr

<div>

    // AArch32_MAIRAttr()
    // ==================
    // Retrieve the memory attribute encoding indexed in the given MAIR
    func AArch32_MAIRAttr(index : integer, mair : bits(64)) => bits(8)
    begin
        assert index < 8;
        return mair[(index * 8) +: 8];
    end;

</div>

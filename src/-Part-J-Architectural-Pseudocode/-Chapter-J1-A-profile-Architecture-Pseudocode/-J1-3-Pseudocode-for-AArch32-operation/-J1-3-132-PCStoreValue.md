##### ​J1.3.132 PCStoreValue

##### J1.3.132 PCStoreValue

<div>

    // PCStoreValue()
    // ==============
    func PCStoreValue() => bits(32)
    begin
        // This function returns the PC value. On architecture versions before Armv7, it
        // is permitted to instead return PC+4, provided it does so consistently. It is
        // used only to describe A32 instructions, so it returns the address of the current
        // instruction plus 8 (normally) or 12 (when the alternative is permitted).
        return PC32();
    end;

</div>

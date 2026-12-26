##### ​J1.2.385 AuthDA

##### J1.2.385 AuthDA

<div>

    // AuthDA()
    // ========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with the extension of the address bits. The instruction checks a pointer
    // authentication code in the pointer authentication code field bits of x, using the same
    // algorithm and key as AddPACDA().
    func AuthDA(x : bits(64), y : bits(64), is_combined : boolean) => bits(64)
    begin
        let APDAKey_EL1 : bits(128) = APDAKeyHi_EL1()[63:0] :: APDAKeyLo_EL1()[63:0];
        if !IsAPDAKeyEnabled() then
            return x;
        else
            return Auth(x, y, APDAKey_EL1, TRUE, ‘0’, is_combined);
        end;
    end;

</div>

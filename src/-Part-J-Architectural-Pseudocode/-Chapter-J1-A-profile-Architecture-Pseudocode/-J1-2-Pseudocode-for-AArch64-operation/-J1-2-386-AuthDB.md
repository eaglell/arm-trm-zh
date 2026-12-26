##### ​J1.2.386 AuthDB

##### J1.2.386 AuthDB

<div>

    // AuthDB()
    // ========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with the extension of the address bits. The instruction checks a
    // pointer authentication code in the pointer authentication code field bits of x, using
    // the same algorithm and key as AddPACDB().
    func AuthDB(x : bits(64), y : bits(64), is_combined : boolean) => bits(64)
    begin
        let APDBKey_EL1 : bits(128) = APDBKeyHi_EL1()[63:0] :: APDBKeyLo_EL1()[63:0];
        if !IsAPDBKeyEnabled() then
            return x;
        else
            return Auth(x, y, APDBKey_EL1, TRUE, ‘1’, is_combined);
        end;
    end;

</div>

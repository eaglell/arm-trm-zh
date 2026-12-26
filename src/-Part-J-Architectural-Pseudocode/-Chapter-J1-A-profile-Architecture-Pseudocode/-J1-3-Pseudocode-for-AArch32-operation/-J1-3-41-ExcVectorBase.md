##### ​J1.3.41 ExcVectorBase

##### J1.3.41 ExcVectorBase

<div>

    // ExcVectorBase()
    // ===============
    func ExcVectorBase() => bits(32)
    begin
        if SCTLR().V == ‘1’ then  // Hivecs selected, base = 0xFFFF0000
            return Ones{16}::Zeros{16};
        else
            return VBAR()[31:5]::Zeros{5};
        end;
    end;

</div>

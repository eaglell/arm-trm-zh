##### ​J1.4.174 Undefined

##### J1.4.174 Undefined

<div>

    // Undefined()
    // ===========
    noreturn func Undefined()
    begin
        if UsingAArch32() then
            AArch32_Undefined();
        else
            AArch64_Undefined();
        end;
    end;

</div>

##### ​J1.4.696 UsingAArch32

##### J1.4.696 UsingAArch32

<div>

    // UsingAArch32()
    // ==============
    // Return TRUE if the current Exception level is using AArch32, FALSE if using AArch64_
    readonly func UsingAArch32() => boolean
    begin
        let aarch32 : boolean = (PSTATE.nRW == ‘1’);
        if !HaveAArch32() then assert !aarch32; end;
        if !HaveAArch64() then assert aarch32; end;
        return aarch32;
    end;

</div>

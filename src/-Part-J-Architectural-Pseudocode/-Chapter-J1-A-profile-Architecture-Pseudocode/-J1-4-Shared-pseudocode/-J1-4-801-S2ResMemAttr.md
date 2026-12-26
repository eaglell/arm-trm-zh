##### ​J1.4.801 S2ResMemAttr

##### J1.4.801 S2ResMemAttr

<div>

    // S2ResMemAttr()
    // ==============
    // Determine whether a reserved value occupies stage 2 MemAttr field when FWB is 0
    func S2ResMemAttr(s2aarch64 : boolean, attr : bits(4)) => boolean
    begin
        case attr of
            when ‘0100’ => return !(s2aarch64 && IsFeatureImplemented(FEAT_MTE_PERM));
            when ‘1x00’ => return TRUE;
            otherwise   => return FALSE;
        end;
    end;

</div>

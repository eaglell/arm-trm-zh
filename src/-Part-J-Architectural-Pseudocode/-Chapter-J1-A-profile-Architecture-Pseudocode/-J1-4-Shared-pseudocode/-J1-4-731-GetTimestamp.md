##### ​J1.4.731 GetTimestamp

##### J1.4.731 GetTimestamp

<div>

    // GetTimestamp()
    // ==============
    // Returns the Timestamp depending on the type
    func GetTimestamp(timeStampType : TimeStamp) => bits(64)
    begin
        case timeStampType of
            when TimeStamp_Physical =>
                return PhysicalCountInt();
            when TimeStamp_Virtual =>
                return PhysicalCountInt() - CNTVOFF_EL2();
            when TimeStamp_OffsetPhysical =>
                let physoff : bits(64) = if PhysicalOffsetIsValid() then CNTPOFF_EL2() else Zeros{64};
                return PhysicalCountInt() - physoff;
            when TimeStamp_None =>
                return Zeros{64};
            when TimeStamp_CoreSight =>
                return ImpDefBits{64}(“CoreSight timestamp”);
            otherwise =>
                unreachable;
        end;
    end;

</div>

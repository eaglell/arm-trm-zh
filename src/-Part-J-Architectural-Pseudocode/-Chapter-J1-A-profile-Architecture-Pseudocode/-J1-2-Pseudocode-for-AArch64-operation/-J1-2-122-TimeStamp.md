##### ​J1.2.122 TimeStamp

##### J1.2.122 TimeStamp

<div>

    // TimeStamp
    // =========
    type TimeStamp of enumeration {
        TimeStamp_None,              // No timestamp
        TimeStamp_CoreSight,         // CoreSight time (IMPLEMENTATION DEFINED)
        TimeStamp_Physical,          // Physical counter value with no offset
        TimeStamp_OffsetPhysical,    // Physical counter value minus CNTPOFF_EL2
        TimeStamp_Virtual  };        // Physical counter value minus CNTVOFF_EL2

</div>

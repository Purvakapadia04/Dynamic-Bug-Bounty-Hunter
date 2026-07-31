import ScanForm from "../components/ScanForm";

function NewScan() {

  return (

    <>

      <header className="header">

        <h1>Start New Security Scan</h1>

        <p>
          Launch an AI-powered vulnerability assessment against your target application.
        </p>

      </header>

      <ScanForm />

    </>

  );

}

export default NewScan;
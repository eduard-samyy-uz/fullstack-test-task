"use client";

import { Alert, Col, Container, Row } from "react-bootstrap";

import { AlertTable } from "../components/AlertTable";
import { FileTable } from "../components/FileTable";
import { PageHeader } from "../components/PageHeader";
import { UploadModal } from "../components/UploadModal";
import { useFileManager } from "../hooks/useFileManager";

export default function Page() {
  const {
    files,
    alerts,
    isLoading,
    isSubmitting,
    showModal,
    title,
    errorMessage,
    setShowModal,
    setTitle,
    setSelectedFile,
    loadData,
    handleSubmit,
  } = useFileManager();

  return (
    <Container fluid className="py-4 px-4 bg-light min-vh-100">
      <Row className="justify-content-center">
        <Col xxl={10} xl={11}>
          <PageHeader
            onRefresh={() => void loadData()}
            onAddFile={() => setShowModal(true)}
          />

          {errorMessage ? (
            <Alert variant="danger" className="shadow-sm">
              {errorMessage}
            </Alert>
          ) : null}

          <FileTable files={files} isLoading={isLoading} />
          <AlertTable alerts={alerts} isLoading={isLoading} />
        </Col>
      </Row>

      <UploadModal
        show={showModal}
        title={title}
        isSubmitting={isSubmitting}
        onHide={() => setShowModal(false)}
        onTitleChange={setTitle}
        onFileChange={setSelectedFile}
        onSubmit={handleSubmit}
      />
    </Container>
  );
}

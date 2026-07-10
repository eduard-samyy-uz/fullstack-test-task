import { Button, Card, Col, Row } from "react-bootstrap";

type PageHeaderProps = {
  onRefresh: () => void;
  onAddFile: () => void;
};

export function PageHeader({ onRefresh, onAddFile }: PageHeaderProps) {
  return (
    <Card className="shadow-sm border-0 mb-4">
      <Card.Body className="p-4">
        <Row className="justify-content-between align-items-start g-3">
          <Col>
            <h1 className="h3 mb-2">Управление файлами</h1>
            <p className="text-secondary mb-0">
              Загрузка файлов, просмотр статусов обработки и ленты алертов.
            </p>
          </Col>
          <Col xs="auto">
            <div className="d-flex gap-2">
              <Button variant="outline-secondary" onClick={onRefresh}>
                Обновить
              </Button>
              <Button variant="primary" onClick={onAddFile}>
                Добавить файл
              </Button>
            </div>
          </Col>
        </Row>
      </Card.Body>
    </Card>
  );
}

resource "random_id" "mlflow_bucket_id" {
  byte_length = 4
}

resource "aws_s3_bucket" "mlflow_models" {
  bucket        = "${var.cluster_name}-mlflow-${random_id.mlflow_bucket_id.hex}"
  force_destroy = true
}

resource "aws_iam_role" "mlflow_irsa" {
  name = "${var.cluster_name}-mlflow-irsa"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Federated = aws_iam_openid_connect_provider.eks.arn }
      Action    = "sts:AssumeRoleWithWebIdentity"
      Condition = {
        StringEquals = {
          "${local.oidc_issuer_host}:sub" = "system:serviceaccount:mlops:mlflow-sa"
          "${local.oidc_issuer_host}:aud" = "sts.amazonaws.com"
        }
      }
    }]
  })
}

resource "aws_iam_role_policy" "mlflow_s3" {
  name = "MLflowS3Access"
  role = aws_iam_role.mlflow_irsa.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject", "s3:PutObject", "s3:DeleteObject", "s3:ListBucket"]
      Resource = [aws_s3_bucket.mlflow_models.arn, "${aws_s3_bucket.mlflow_models.arn}/*"]
    }]
  })
}
